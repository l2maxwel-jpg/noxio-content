# Blender 3D insert for s22 (warehouse): a shelf with three green dresses and five buyers for them, then Noxio's
# warehouse rack (dress 3 → 2, skirt 0), a box leaving for Аня, reserve slips flying into a reserve crate.
# python3 scripts/b3d_s22.py <texdir> <outdir> [first last | test t1,t2,...]   (see b3d_lib.py)
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from b3d_lib import *

COLS = ['#EC4899', '#8B5CF6', '#10B981', '#F59E0B', '#0EA5E9']
m_green = mat_color('green', '#10B981', 0.45, 0, 0.3)
m_wood = mat_color('wood', '#F8FAFC', 0.6)
m_plank = mat_color('plank', '#CBD5E1', 0.55)
m_back = mat_color('back', '#D1FAE5', 0.8)
m_crate = mat_color('crate', '#F59E0B', 0.5, 0, 0.2)
tex = lambda n, f, e=0.12: mat_tex(n, f, e)

# ---------- phase A: three dresses, five buyers ----------
hdr = quad('hdr', 4.6, 0.66, tex('hdrm', 'hdr.png'), 0.04)
shelfA = empty('shelfA')
pl = box('plA', 3.9, 0.9, 0.12, m_plank, 0.03); parent(pl, shelfA, (0, 0, -0.06))
for x in (-1.6, 1.6):
    br = box(f'brA{x}', 0.1, 0.5, 0.35, m_plank, 0.02); parent(br, shelfA, (x, 0.1, -0.28))
boxesA = []
for i in range(3):
    g = empty(f'bA{i}')
    b = box(f'bAb{i}', 1.0, 0.8, 0.78, m_green, 0.07); parent(b, g, (0, 0, 0.39))
    d = quad(f'bAd{i}', 0.55, 0.55, tex(f'bAdm{i}', 'dress.png', 0.3)); parent(d, g, (0, -0.41, 0.39))
    boxesA.append(g)
coins = []
for i in range(5):
    g = empty(f'coin{i}')
    c = cyl(f'cc{i}', 0.36, 0.14, mat_color(f'cm{i}', COLS[i], 0.35, 0, 0.5)); parent(c, g, (0, 0, 0), (math.pi / 2, 0, 0))
    l = quad(f'cl{i}', 0.5, 0.5, tex(f'clm{i}', f'L{i}.png', 0.3)); parent(l, g, (0, -0.08, 0))
    coins.append(g)

# ---------- phase B: the warehouse rack ----------
rack = empty('rack')
for x in (-3.05, 0.0, 3.05):
    p = box(f'post{x}', 0.12, 0.9, 1.6, m_wood, 0.03); parent(p, rack, (x, 0, 1.42))
tb = box('top', 6.22, 0.9, 0.1, m_wood, 0.03); parent(tb, rack, (0, 0, 2.17))
bp = box('bot', 6.22, 0.9, 0.3, m_wood, 0.04); parent(bp, rack, (0, 0, 0.77))
bk = quad('bk', 6.1, 1.35, m_back); parent(bk, rack, (0, 0.44, 1.5))
lab = [quad(f'lab{i}', 2.6, 0.43, tex(f'labm{i}', f'lab{i}.png', 0.2)) for i in range(2)]
parent(lab[0], rack, (-1.52, -0.47, 0.77)); parent(lab[1], rack, (1.52, -0.47, 0.77))
RX = -1.5  # rack centre x
BXB = [-3.95, -3.03, -2.11]
boxesB = []
for i in range(3):
    g = empty(f'bB{i}')
    b = box(f'bBb{i}', 0.82, 0.7, 0.6, m_green, 0.06); parent(b, g, (0, 0, 0.3))
    d = quad(f'bBd{i}', 0.42, 0.42, tex(f'bBdm{i}', 'dress.png', 0.3)); parent(d, g, (0, -0.36, 0.3))
    boxesB.append(g)
yes = quad('yes', 1.85, 0.47, tex('yesm', 'yes.png'), 0.03)
no = quad('no', 1.1, 0.47, tex('nom', 'no.png'), 0.03)
n3 = quad('n3', 0.52, 0.52, tex('n3m', 'n3.png'), 0.04)
n2 = quad('n2', 0.52, 0.52, tex('n2m', 'n2.png'), 0.04)
n0 = quad('n0', 0.52, 0.52, tex('n0m', 'n0.png'), 0.04)
crate = empty('crate')
cb = box('cb', 2.3, 1.0, 0.85, m_crate, 0.08); parent(cb, crate, (0, 0, 0.425))
rzl = quad('rzl', 1.75, 0.47, tex('rzm', 'rz.png', 0.2)); parent(rzl, crate, (0, -0.52, 0.43))
title = quad('title', 2.5, 0.53, tex('titm', 'title.png', 0.2), 0.04)
slips = [quad(f'sl{i}', 1.3, 0.47, tex(f'slm{i}', f's{i}.png', 0.2), 0.03) for i in range(2)]
SLIP = [(22.15, (0.6, -0.3)), (24.41, (0.9, -0.85))]   # time, start (x, z) next to that comment row

def phase_a(t):
    set_cam(lerp(-5, 4, sine_io(clamp(t / 14))), 4.0)
    out = prog(t, 13.75, 0.35, cubic_in); up = 0
    k = prog(t, 0.3, 0.45, back_out)
    place(hdr, (-2.0, -0.3, 1.88 + up), (0, 0, 0), k)
    k = prog(t, 0.25, 0.5, back_out)
    place(shelfA, (-2.75, 0, lerp(-1.5, 0.62, k) + up), (0, 0, 0), k)
    count = [8.12, 8.52, 8.92]   # "3… 2… 1…?" — the boxes hop one by one
    for i, g in enumerate(boxesA):
        k = prog(t, 0.45 + 0.12 * i, 0.6, bounce_out)
        hop = 0.35 * pulse(t, count[i], 0.35) + 0.12 * pulse(t, 10.33 + 0.1 * i, 0.3)
        place(g, (-3.95 + 1.2 * i, 0, lerp(4.0, 0.62, k) + hop + up), (0, 8 * pulse(t, count[i], 0.35), 3 - 3 * i), 1 if t >= 0.45 + 0.12 * i else 0)
    for i, g in enumerate(coins):
        t0 = 4.76 + 0.12 * i; k = prog(t, t0, 0.6, bounce_out)
        shake = 12 * math.sin(t * 22 + i) * pulse(t, 9.0 + 0.08 * i, 0.9)   # "1…?" — who gets it?
        place(g, (0.8 + 0.82 * i, -0.2, lerp(3.5, 0.98, k) + 0.06 * math.sin(t * 2 + i) + up),
              (0, shake, lerp(-90, 0, k) + 10 * math.sin(t * 1.3 + i)), 1 if t >= t0 else 0)

def phase_b(t):
    set_cam(lerp(4, -4, sine_io(clamp((t - 14) / 15))), 7.0)
    out = prog(t, 28.95, 0.35, cubic_in); up = 0
    k = prog(t, 14.15, 0.6, bounce_out)
    place(rack, (RX, 0, lerp(4.0, 0, k) + up), (0, 0, 0), 1 if t >= 14.15 else 0)
    for i, g in enumerate(boxesB):
        t0 = 14.55 + 0.12 * i; k = prog(t, t0, 0.55, bounce_out)
        if i == 2 and t >= 20.48:   # the ordered dress leaves for Аня
            k1 = prog(t, 20.48, 0.25, back_out); k2 = prog(t, 20.75, 0.45, lambda q: q * q)
            x = lerp(BXB[i], -3.2, k2); y = lerp(0, -1.1, k1); z = lerp(0.92, -0.05, k2) + 0.7 * math.sin(math.pi * k2)
            place(g, (x, y, z + up), (0, -30 * k2, 20 * k2), 1 - 0.95 * k2 if k2 < 1 else 0)
        else:
            place(g, (BXB[i], 0, lerp(4.0, 0.92, k) + up), (0, 0, 0), 1 if t >= t0 else 0)
    # availability pills and counters
    ky = prog(t, 16.44, 0.3, back_out); kn = prog(t, 16.56, 0.3, back_out)
    place(yes, (-3.55, -0.5, 1.83 + up), (0, 0, 0), ky)
    place(no, (-0.75, -0.5, 1.83 + up), (0, 0, 0), kn)
    place(n0, (1.1, -0.5, 1.83 + up), (0, 0, 0), kn)
    f = clamp((t - 20.48) / 0.3)   # flip 3 → 2 around the vertical axis
    if f < 0.5:
        place(n3, (-1.95, -0.5, 1.83 + up), (0, 0, 180 * f), ky * (1 + 0.25 * pulse(t, 20.48, 0.3))); show(n2, False)
    else:
        place(n2, (-1.95, -0.5, 1.83 + up), (0, 0, -180 * (1 - f)), 1 + 0.25 * pulse(t, 20.48, 0.6)); show(n3, False)
    # reserve crate and title
    kc = prog(t, 14.6, 0.55, bounce_out)
    sq = sum(pulse(t, ts + 0.75, 0.3) for ts, _ in SLIP)
    place(crate, (3.3, 0, lerp(4.0, 0.62, kc) + up), (0, 0, -4), (1 + 0.08 * sq, 1, 1 - 0.12 * sq) if t >= 14.6 else 0)
    place(title, (3.3, -0.3, 1.95 + up), (0, 0, -4), prog(t, 14.8, 0.35, back_out))
    for (ts, (sx, sz)), o in zip(SLIP, slips):
        if ts - 0.05 <= t < ts + 0.8:
            ka = prog(t, ts - 0.05, 0.2, back_out); kf = prog(t, ts + 0.3, 0.45, lambda q: q * q)
            x = lerp(sx, 3.3, kf); z = lerp(sz, 1.2, kf) + 0.9 * math.sin(math.pi * kf)
            place(o, (x, -0.9 + 0.6 * kf, z), (0, 20 * kf, -10 * kf), ka * (1 - 0.85 * kf))
        else:
            show(o, False)

def pose(t):
    A = t < 14.1
    for o in [hdr, shelfA] + boxesA + coins: show(o, False)
    for o in [rack, yes, no, n3, n2, n0, crate, title] + boxesB + slips: show(o, False)
    if t < 0.25: return
    if A: phase_a(t); shrink_all(1 - prog(t, 13.75, 0.35, cubic_in))
    elif t < 29.4: phase_b(t); shrink_all(1 - prog(t, 28.95, 0.35, cubic_in))

run(pose)
