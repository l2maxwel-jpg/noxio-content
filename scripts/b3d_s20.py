# Blender (bpy) 3D insert for s20: a phone with a sale post, an avalanche of comment cards, a magnifier,
# then three shopping bags that the comments fly into, labels by buyer, "на проверку", check badges.
# python3 scripts/b3d_s20.py <texdir> <outdir> [first_frame last_frame | test t1,t2,...]
# Renders 940x450 RGBA PNGs (Cycles, CPU) for the region x 60..1000, y 850..1300 of the 1080x1920 frame.
import bpy, bmesh, math, sys, os, random
from mathutils import Vector

TEX, OUT = sys.argv[1], sys.argv[2]
FPS, W, H = 30, 940, 450
os.makedirs(OUT, exist_ok=True)
random.seed(7)

# ---------- easing ----------
def clamp(x): return max(0.0, min(1.0, x))
def back_out(x, s=1.7): x -= 1; return x * x * ((s + 1) * x + s) + 1
def cubic_out(x): return 1 - (1 - x) ** 3
def cubic_in(x): return x ** 3
def sine_io(x): return 0.5 - 0.5 * math.cos(math.pi * x)
def bounce_out(x):
    n, d = 7.5625, 2.75
    if x < 1 / d: return n * x * x
    if x < 2 / d: x -= 1.5 / d; return n * x * x + 0.75
    if x < 2.5 / d: x -= 2.25 / d; return n * x * x + 0.9375
    x -= 2.625 / d; return n * x * x + 0.984375
def prog(t, t0, dur, ease=cubic_out): return ease(clamp((t - t0) / dur))
def lerp(a, b, k): return a + (b - a) * k
def lerpv(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))

# ---------- scene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = 10
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 3
sc.cycles.diffuse_bounces = 2
sc.cycles.glossy_bounces = 2
sc.cycles.transparent_max_bounces = 6
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = 100
sc.render.film_transparent = True
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.color_mode = 'RGBA'
sc.view_settings.view_transform = 'Standard'
world = bpy.data.worlds.new('w'); sc.world = world
world.use_nodes = True
world.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
world.node_tree.nodes['Background'].inputs[1].default_value = 0.32

def hexc(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (a,)

def mat_color(name, col, rough=0.5, metal=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if coat: b.inputs['Coat Weight'].default_value = coat
    return m

def mat_tex(name, file, emit=0.12):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEX, file))
    im.interpolation = 'Cubic'
    nt.links.new(im.outputs['Color'], b.inputs['Base Color'])
    nt.links.new(im.outputs['Alpha'], b.inputs['Alpha'])
    nt.links.new(im.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = emit
    b.inputs['Roughness'].default_value = 0.4
    b.inputs['Coat Weight'].default_value = 0.15
    return m

def quad(name, w, h, mat, thick=0.0):
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for li, co in zip(range(4), [(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[li].uv = co
    # face normal must point to -y (towards the camera)
    me.polygons[0].flip() if me.polygons[0].normal.y > 0 else None
    me.update()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    me.materials.append(mat)
    if thick:
        sm = ob.modifiers.new('s', 'SOLIDIFY'); sm.thickness = thick; sm.offset = -1
    return ob

def box(name, sx, sy, sz, mat, bevel=0.08):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz))
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); me.materials.append(mat)
    bv = ob.modifiers.new('b', 'BEVEL'); bv.width = bevel; bv.segments = 4; bv.limit_method = 'NONE'
    for p in me.polygons: p.use_smooth = True
    return ob

def empty(name):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); return e

def parent(child, par, loc=(0, 0, 0), rot=(0, 0, 0)):
    child.parent = par; child.location = loc; child.rotation_euler = rot

def torus(name, R, r, mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=48, minor_segments=16)
    ob = bpy.context.active_object; ob.name = name; ob.data.materials.append(mat)
    for p in ob.data.polygons: p.use_smooth = True
    return ob

def cyl(name, r, d, mat):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, vertices=32)
    ob = bpy.context.active_object; ob.name = name; ob.data.materials.append(mat)
    return ob

D2R = math.pi / 180

# camera
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 76.6; cam_d.sensor_width = 36; cam_d.sensor_fit = 'HORIZONTAL'
cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
def set_cam(a_deg, elev_deg, dist=20.0, tz=0.0):
    a, e = a_deg * D2R, elev_deg * D2R
    cam.location = (dist * math.sin(a) * math.cos(e), -dist * math.cos(a) * math.cos(e), tz + dist * math.sin(e))
    cam.rotation_euler = (math.pi / 2 - e, 0, a)

# lights
def area(name, loc, power, size, color=(1, 1, 1)):
    l = bpy.data.lights.new(name, 'AREA'); l.energy = power; l.size = size; l.color = color
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = loc
    d = Vector((0, 0, 0)) - Vector(loc); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return o
area('key', (-6, -9, 8), 1100, 7)
area('rim', (7, 4, 5), 500, 5, (0.85, 1.0, 0.95))


# materials
m_phone = mat_color('phone', '#1E293B', 0.25, 0.4, 0.6)
m_bag = [mat_color('bag0', '#F472B6', 0.5, 0, 0.3), mat_color('bag1', '#A78BFA', 0.5, 0, 0.3), mat_color('bag2', '#34D399', 0.5, 0, 0.3)]
m_handle = [mat_color('h0', '#DB2777', 0.4), mat_color('h1', '#7C3AED', 0.4), mat_color('h2', '#059669', 0.4)]
m_ink = mat_color('ink', '#0B1F1A', 0.3, 0.6)
m_glass = bpy.data.materials.new('glass'); m_glass.use_nodes = True
gb = m_glass.node_tree.nodes['Principled BSDF']
gb.inputs['Base Color'].default_value = hexc('#E0F2FE'); gb.inputs['Alpha'].default_value = 0.18; gb.inputs['Roughness'].default_value = 0.05

# phone
phone = empty('phone')
body = box('body', 1.6, 0.16, 3.2, m_phone, 0.14); parent(body, phone)
screen = quad('screen', 1.4, 2.94, mat_tex('scr', 'screen.png', 0.3)); parent(screen, phone, (0, -0.085, 0))

# comment cards
CM = 9
chips = []
for i in range(CM):
    o = quad(f'c{i}', 3.3, 0.78, mat_tex(f'cm{i}', f'c{i}.png'), 0.05); chips.append(o)
FIN = [(-0.45, 1.75, 0), (-0.45, 0.92, 0), (-0.45, 0.09, 0), (2.95, 1.8, 6), (3.05, 1.02, -7), (1.0, 0.5, 9),
       (2.9, 0.25, 4), (-0.2, -0.62, -5), (2.85, -0.6, 3)]
WOB = [(random.uniform(-14, 14), random.uniform(-12, 12)) for _ in range(CM)]

# magnifier
mag = empty('mag')
ring = torus('ring', 0.42, 0.065, m_ink); parent(ring, mag, (0, 0, 0), (math.pi / 2, 0, 0))
lens = cyl('lens', 0.4, 0.03, m_glass); parent(lens, mag, (0, 0, 0), (math.pi / 2, 0, 0))
hnd = cyl('hnd', 0.07, 0.75, m_ink); parent(hnd, mag, (0.52, 0, -0.52), (0, 45 * D2R, 0))

# bags
BX = [-3.1, 0.0, 3.1]
bags, labels, checks = [], [], []
for i in range(3):
    g = empty(f'bag{i}')
    b = box(f'bb{i}', 2.75, 1.0, 1.6, m_bag[i], 0.1); parent(b, g, (0, 0, 0.8))
    sh = quad(f'sh{i}', 3.6, 1.6, mat_tex(f'shm{i}', 'shadow.png', 0)); parent(sh, g, (0.25, 0.1, 0.01), (-math.pi / 2, 0, 0))
    h = torus(f'hd{i}', 0.5, 0.07, m_handle[i]); parent(h, g, (0, 0, 1.6), (math.pi / 2, 0, 0))
    lb = quad(f'lb{i}', 2.45, 1.39, mat_tex(f'lbm{i}', f'lab{i}.png', 0.15), 0.03); parent(lb, g, (0, -0.53, 0.8))
    ck = quad(f'ck{i}', 0.72, 0.72, mat_tex(f'ckm{i}', 'chk.png', 0.15), 0.04); parent(ck, g, (1.2, -0.56, 1.6))
    bags.append(g); labels.append(lb); checks.append(ck)
rev = quad('rev', 2.3, 0.6, mat_tex('revm', 'rev.png', 0.15), 0.04)

FLY = [(0, 0, 12.4), (1, 1, 12.7), (4, 2, 13.0), (3, 0, 13.3), (5, 1, 13.6), (8, 2, 13.9)]  # chip, bag, time
FLYX = [-2.2, 0.4, 2.6, -2.8, -0.3, 2.0]

def show(o, on):
    o.hide_render = not on
    for c in o.children: show(c, on)

def place(o, loc, rot=(0, 0, 0), s=1.0):
    o.location = loc; o.rotation_euler = tuple(r * D2R for r in rot)
    o.scale = (s, s, s) if not isinstance(s, tuple) else s
    show(o, (s if not isinstance(s, tuple) else min(s)) > 0.002)

# ---------- timeline ----------
def pose(t):
    P1 = t < 11.95
    if P1:
        set_cam(lerp(-7, 6, sine_io(clamp(t / 11.5))), 2.0)
        out = prog(t, 11.45, 0.45, cubic_in)
        # phone
        k = prog(t, 0.25, 0.55, back_out)
        fl = 0.05 * math.sin(t * 1.6)
        place(phone, (lerp(-2.6, -3.75, k), -0.2, lerp(-1.4, 0.55, k) + fl + out * 4.5), (-6, 0, lerp(55, 22, k)), lerp(0.55, 1, k) * (1 - 0.3 * out))
        if t < 0.25: show(phone, False)
        # comment cards
        for i, o in enumerate(chips):
            fx, fz, rr = FIN[i]
            y = -0.25 - 0.04 * i - (0.5 if i == 5 else 0)
            if i < 3:
                t0 = [0.5, 0.9, 1.3][i]; k = prog(t, t0, 0.45, back_out)
                x = lerp(-3.2, fx, k); z = lerp(0.6, fz, k) + 0.6 * math.sin(math.pi * clamp((t - t0) / 0.45))
                s = lerp(0.15, 1, k)
                j = prog(t, 3.1, 0.9, lambda q: math.sin(q * math.pi) * (1 - q))  # jolt when the flood lands
                x += 0.18 * j * (1 if i % 2 else -1); rz = rr + 7 * j * (1 if i % 2 else -1)
                rot = (WOB[i][0] * (1 - k), rz, WOB[i][1] * (1 - k))
                vis = t >= t0
            else:
                t0 = 3.1 + (i - 3) * 0.12; k = prog(t, t0, 0.6, bounce_out)
                x = fx; z = lerp(fz + 3.6, fz, k); s = 1.0
                rot = (WOB[i][0] * (1 - k) * 2, rr + 25 * (1 - k), WOB[i][1] * (1 - k) * 2)
                vis = t >= t0
            # re-reading: each card pulses as the magnifier passes
            rp = 7.35 + i * 0.27
            pulse = math.sin(math.pi * clamp((t - rp) / 0.3)) if rp <= t <= rp + 0.3 else 0
            s *= 1 + 0.1 * pulse
            x += 0.0; z += out * (4.5 + 0.3 * i)
            place(o, (x, y - 0.25 * pulse, z), rot, s * (1 - 0.35 * out) if vis else 0)
        # magnifier sweeping over the cards in order
        if 7.1 <= t < 10.3:
            u = clamp((t - 7.35) / (8 * 0.27 + 0.15)) * 8
            a, b = int(min(u, 7)), int(min(u, 7)) + 1
            q = sine_io(u - a)
            p0 = (FIN[a][0] - 0.5, FIN[a][1]); p1 = (FIN[b][0] - 0.5, FIN[b][1])
            mx, mz = lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q)
            k = prog(t, 7.1, 0.25, back_out) * (1 - prog(t, 9.85, 0.3, cubic_in))
            place(mag, (mx + 0.15, -0.95, mz - 0.1), (0, 0, -10 + 6 * math.sin(t * 5)), 0.95 * k)
        else:
            show(mag, False)
        for o in bags + [rev]: show(o, False)
        return
    # ---------- phase 2: bags ----------
    show(phone, False); show(mag, False)
    set_cam(lerp(6, -4, sine_io(clamp((t - 11.9) / 7.2))), 8.0, 20.0, 0.25)
    gone = prog(t, 19.05, 0.4, cubic_in)
    for i, g in enumerate(bags):
        t0 = 11.8 + 0.15 * i; k = prog(t, t0, 0.7, bounce_out)
        z = lerp(4.5, -1.45, k)
        # squash when a chip lands in this bag, hop when the check pops
        sq = 0
        for (ci, bi, tf) in FLY:
            if bi == i:
                ta = tf + 0.6
                if ta <= t <= ta + 0.35: sq = math.sin(math.pi * (t - ta) / 0.35)
        hop = math.sin(math.pi * clamp((t - (18.46 + 0.1 * i)) / 0.4)) if t >= 18.46 + 0.1 * i else 0
        lab = math.sin(math.pi * clamp((t - (14.39 + 0.2 * i)) / 0.35)) if t >= 14.39 + 0.2 * i else 0
        z += 0.3 * hop + 0.15 * lab - gone * 5
        sx = 1 + 0.08 * sq; sz = 1 - 0.1 * sq
        place(g, (BX[i], 0, z), (0, 0, 4 * math.sin(t * 1.3 + i) - 6 * (i - 1)), (sx, 1.0, sz) if t >= t0 else 0)
        # label and check badge (children: scale relative to the bag)
        kl = prog(t, 14.39 + 0.2 * i, 0.35, back_out)
        labels[i].scale = (kl, kl, kl); labels[i].hide_render = kl < 0.01 or t < t0
        kc = prog(t, 18.46 + 0.1 * i, 0.35, lambda q: back_out(q, 2.6))
        checks[i].scale = (kc, kc, kc); checks[i].hide_render = kc < 0.01 or t < t0
    # comment cards flying into the bags
    for o in chips: show(o, False)
    for n, (ci, bi, tf) in enumerate(FLY):
        o = chips[ci]
        if tf - 0.25 <= t < tf + 0.62:
            ka = prog(t, tf - 0.25, 0.22, back_out)
            kf = prog(t, tf + 0.15, 0.45, lambda q: q * q)
            sx, sz0 = FLYX[n], 1.85
            ex, ez = BX[bi], 0.35
            x = lerp(sx, ex, kf); z = lerp(sz0, ez, kf) + 1.1 * math.sin(math.pi * kf)
            s = 0.55 * ka * (1 - 0.92 * kf)
            place(o, (x, -0.9, z), (0, -25 * kf * (1 if ex > sx else -1), 0), s)
    # the unclear comment and the "на проверку" pill
    c2 = chips[2]
    if 16.1 <= t:
        k = prog(t, 16.1, 0.4, back_out); wob = math.sin(math.pi * clamp((t - 16.8) / 0.4)) if t >= 16.8 else 0
        place(c2, (-1.55, -0.9, 1.6 + gone * 5), (0, 6 * wob, 0), 0.8 * k)
        kr = prog(t, 16.8, 0.35, lambda q: back_out(q, 2.4))
        place(rev, (2.1, -0.9, 1.6 + gone * 5), (0, -3, 0), kr)
    else:
        show(rev, False)

def render(f, path):
    t = f / FPS
    pose(t)
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)

args = sys.argv[3:]
if args and args[0] == 'test':
    for ts in args[1].split(','):
        f = round(float(ts) * FPS); render(f, os.path.join(OUT, f'test_{float(ts):05.2f}.png'))
else:
    a, b = int(args[0]), int(args[1])
    for f in range(a, b + 1):
        p = os.path.join(OUT, f'{f:04d}.png')
        if not os.path.exists(p): render(f, p)
