# Blender 3D insert for s24 (hangers, PL): a clothes rail with a dress on a hanger and a paper tag on a string where the
# code and the buyer's name get written; then the manual road: four stations on a path and a parcel hopping slowly
# from one to the next. Texts on the right (chat) and everything after 13.7 s stay in HTML.
# python3 scripts/b3d_s24.py <texdir> <outdir> [first last | test t1,t2,...]   (see b3d_lib.py)
import os, sys, json; sys.path.insert(0, os.path.dirname(__file__))
from b3d_lib import *

EP = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'episodes', 's24.json')))
T, R = EP['data']['tag'], EP['data']['road']
tex = lambda n, f, e=0.12: mat_tex(n, f, e)
m_chrome = mat_color('chrome', '#CBD5E1', 0.15, 1.0)
m_wood = mat_color('woodh', '#C08457', 0.5)
m_string = mat_color('string', '#A16207', 0.7)
m_path = mat_color('path', '#E2E8F0', 0.7)
m_post = mat_color('post', '#94A3B8', 0.4, 0.2)
m_amber = mat_color('amber', '#F59E0B', 0.35, 0, 0.5)
m_parcel = mat_color('parcel', '#D6A46A', 0.65)
m_tape = mat_color('tape', '#F8FAFC', 0.5)

# ---------- rail, hanger, dress, tag ----------
rail = cyl('rail', 0.05, 2.7, m_chrome); RAILZ = 2.02
hanger = empty('hanger')
hook = torus('hook', 0.14, 0.025, m_chrome); parent(hook, hanger, (0, 0, -0.02), (math.pi / 2, 0, 0))
for sgn in (-1, 1):
    arm = cyl(f'arm{sgn}', 0.045, 0.95, m_wood); parent(arm, hanger, (0.4 * sgn, 0, -0.34), (0, -sgn * 59 * D2R, 0))
bar = cyl('hbar', 0.03, 1.62, m_wood); parent(bar, hanger, (0, 0, -0.58), (0, math.pi / 2, 0))
dress = quad('dress', 1.75, 1.75, tex('dressm', 'dress.png', 0.15), 0.06); parent(dress, hanger, (0, 0.02, -1.25))
tagp = empty('tagp')   # pivot on the rail, right of the hanger
string = cyl('str', 0.014, 0.3, m_string); parent(string, tagp, (0, 0, -0.15))
NT = 9
tags = [quad(f'tag{k}', 1.9, 1.57, tex(f'tagm{k}', f'tag{k}.png', 0.2), 0.03) for k in range(NT)]
for o in tags: parent(o, tagp, (0, -0.03, -1.05))

def tag_state(t):
    k = 0
    for i in range(len(T['code'])):
        if t >= T['codeAt'] + i * 0.1: k = i + 1
    for i in range(len(T['name'])):
        if t >= T['nameAt'] + i * 0.08: k = len(T['code']) + 1 + i
    return k

# ---------- the road ----------
NX = [-3.65, -1.22, 1.22, 3.65]
road = empty('road')
pth = box('pth', 8.1, 0.9, 0.12, m_path, 0.05); parent(pth, road, (0, 0, -1.4))
posts, caps, labels = [], [], []
for i, x in enumerate(NX):
    p = cyl(f'post{i}', 0.26, 0.28, m_post); parent(p, road, (x, 0, -1.2)); posts.append(p)
    c = cyl(f'cap{i}', 0.27, 0.1, m_amber); parent(c, road, (x, 0, -1.03)); caps.append(c)
    l = quad(f'nl{i}', 2.1, 0.5, tex(f'nlm{i}', f'nd{i}.png', 0.2), 0.03); parent(l, road, (x, -0.55, -1.86)); labels.append(l)
parcel = empty('parcel')
pb = box('pb', 0.8, 0.66, 0.6, m_parcel, 0.04); parent(pb, parcel, (0, 0, 0.3))
pt = box('pt', 0.14, 0.67, 0.61, m_tape, 0.01); parent(pt, parcel, (0, 0, 0.3))

def pose(t):
    for o in [rail, hanger, road, parcel, tagp]: show(o, False)
    if t < T['from'] or t > 13.76: return
    set_cam(lerp(-2, 5, sine_io(clamp((t - 0.4) / 13.3))), 6.0)
    out = prog(t, 13.45, 0.3, cubic_in); up = -0.4 * out; so = 1 - out
    k = prog(t, T['from'], 0.4, cubic_out)
    rail.location = (-3.25, 0.0, RAILZ + up); rail.rotation_euler = (0, math.pi / 2, 0); rail.scale = (k * so, k * so, so); show(rail, k > 0.01)
    kh = prog(t, T['from'] + 0.15, 0.7, back_out)
    sway = 5 * math.sin(t * 1.4) * (1 - 0.6 * clamp((t - 2) / 4))
    place(hanger, (lerp(-6.0, -3.85, kh), 0.25, RAILZ + up), (0, sway, 0), 0.95 * so)
    # paper tag: swings in at cardAt, wobbles when the pen "writes", damped afterwards
    ta = T['cardAt']
    if t < ta: tagp.scale = (0, 0, 0); show(tagp, False)
    else:
        q = t - ta
        ang = -4 + (-30 + 4) * math.exp(-3.5 * q) * math.cos(9 * q) + 4 * pulse(t, T['codeAt'], 0.35) + 3 * pulse(t, T['nameAt'], 0.4)
        ang += 2.5 * math.sin(t * 2.1)
        tagp.location = (-2.75, -0.15, RAILZ + up); tagp.scale = (so, so, so); show(tagp, True); tagp.rotation_euler = (0, ang * D2R, 0)
        ks = tag_state(t)
        for i, o in enumerate(tags): o.hide_render = i != ks
        for i, o in enumerate(tags):
            if i == ks: s = 1 + 0.06 * pulse(t, max(T['codeAt'], T['nameAt']) if ks > 3 else T['codeAt'], 0.2); o.scale = (s, s, s)
    # road
    if t >= R['from'] - 0.05:
        kr = prog(t, R['from'], 0.45, back_out)
        place(road, (0, 0, lerp(-2.5, -0.1, kr) + up), (0, 0, 0), kr * so)
        reached = [t >= n[1] for n in R['nodes']]
        for i in range(4):
            caps[i].hide_render = not reached[i] or kr < 0.01
            caps[i].scale = (1, 1, 1 + 0.6 * pulse(t, R['nodes'][i][1], 0.3))
        # parcel: walks slowly with little hops between the stations
        x = NX[0]; hop = 0.0
        for i in range(1, 4):
            t1 = R['nodes'][i][1] - 0.6
            if t >= t1:
                q = clamp((t - t1) / 0.7)
                x = lerp(NX[i - 1], NX[i], sine_io(q))
                if q < 1: hop = abs(math.sin(q * math.pi * 3)) * 0.35
        kp = prog(t, R['nodes'][0][1] - 0.2, 0.35, back_out)
        place(parcel, (x + 0.0, -0.05, -1.08 + hop + up + lerp(1.5, 0, kp)), (0, -10 * hop, 0), kp * so)

run(pose)
