# Shared helpers for the Blender (bpy) 3D inserts of Kaja episodes (b3d_sNN.py): scene, easing, meshes, textured
# cards, camera, lights, frame loop. A scene script does `from b3d_lib import *`, builds objects, defines pose(t)
# and calls run(pose). Output: 940x450 RGBA PNGs for the region x 60..1000, y 850..1300 of the 1080x1920 frame
# (1 Blender unit = 100 px at the y = 0 plane; frame centre = (0, 0)).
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

def show(o, on):
    o.hide_render = not on
    for c in o.children: show(c, on)

def place(o, loc, rot=(0, 0, 0), s=1.0):
    o.location = loc; o.rotation_euler = tuple(r * D2R for r in rot)
    o.scale = (s, s, s) if not isinstance(s, tuple) else s
    show(o, (s if not isinstance(s, tuple) else min(s)) > 0.002)

def pulse(t, t0, dur):
    return math.sin(math.pi * clamp((t - t0) / dur)) if t >= t0 else 0.0

def run(pose):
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

def shrink_all(f):
    """Exit by shrinking in place (flying out of the region would be cut at its edge)."""
    if f >= 1: return
    for o in sc.objects:
        if o.parent is None and o.type in ('MESH', 'EMPTY') and not o.hide_render:
            o.scale = tuple(v * max(f, 0) for v in o.scale)
            if f <= 0.01: show(o, False)
