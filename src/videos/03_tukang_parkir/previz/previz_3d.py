"""previz_3d.py - a tiny 3D projector for storyboard panels (metres; x right, y up, z forward). Concept only; the real build is in the engine."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from previz_lib import *

class Cam:
    def __init__(s, pos, look, W=330, H=587, fov=52):
        s.pos, s.W, s.H = pos, W, H; dx, dy, dz = look[0] - pos[0], look[1] - pos[1], look[2] - pos[2]
        s.yaw = math.atan2(dx, dz); s.pitch = math.atan2(dy, math.hypot(dx, dz)); s.f = (H / 2) / math.tan(math.radians(fov / 2))
    def cam(s, p):
        x, y, z = p[0] - s.pos[0], p[1] - s.pos[1], p[2] - s.pos[2]; c, sn = math.cos(s.yaw), math.sin(s.yaw)
        xr, zr = c * x - sn * z, sn * x + c * z; cp, sp = math.cos(s.pitch), math.sin(s.pitch)
        return (xr, y * cp - zr * sp, zr * cp + y * sp)
    def scr(s, q): return (s.W / 2 + s.f * q[0] / q[2], s.H / 2 - s.f * q[1] / q[2])
    def proj(s, p):
        q = s.cam(p); return (s.scr(q), q[2]) if q[2] > 0.15 else (None, q[2])
    def clip(s, pts, near=0.2):
        Q = [s.cam(p) for p in pts]; out = []
        for i in range(len(Q)):
            a, b = Q[i], Q[(i + 1) % len(Q)]; ina, inb = a[2] >= near, b[2] >= near
            if ina: out.append(a)
            if ina != inb:
                t = (near - a[2]) / (b[2] - a[2]); out.append(tuple(a[k] + t * (b[k] - a[k]) for k in range(3)))
        return out
    def horizon_y(s): return s.H / 2 - s.f * math.tan(s.pitch)

class Scene:
    def __init__(s, cam): s.cam = cam; s.items = []; s.cv = Cv(cam.W, cam.H, (200, 225, 240), S=2)
    def add(s, depth, fn): s.items.append((depth, fn))
    def poly(s, pts, col, ink=INK, lw=1.3, depth=None):
        Q = s.cam.clip(pts)
        if len(Q) < 3: return
        sp = [s.cam.scr(q) for q in Q]; d = depth if depth is not None else sum(q[2] for q in Q) / len(Q)
        s.add(d, lambda sp=sp, col=col, ink=ink, lw=lw: s.cv.poly(sp, col, ink, lw))
    def box(s, x0, y0, z0, x1, y1, z1, col, ink=INK, lw=1.3, top=None):
        c = s.cam.pos; faces = [((0, -1, 0), [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)]), ((0, 1, 0), [(x0, y1, z0), (x0, y1, z1), (x1, y1, z1), (x1, y1, z0)]),
            ((0, 0, -1), [(x0, y0, z0), (x0, y1, z0), (x1, y1, z0), (x1, y0, z0)]), ((0, 0, 1), [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]),
            ((-1, 0, 0), [(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)]), ((1, 0, 0), [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)])]
        for n, f in faces:
            ctr = [sum(p[i] for p in f) / 4 for i in range(3)]
            if sum(n[i] * (c[i] - ctr[i]) for i in range(3)) <= 0: continue
            k = 1.10 if n[1] == 1 else (1.0 if n[0] <= 0 and n[2] <= 0 else 0.82); cc = top if (n[1] == 1 and top) else tuple(min(255, int(v * k)) for v in col)
            s.poly(f, cc, ink, lw)
    def disc(s, cx, cy, cz, r, axis, col, ink=INK, lw=1.2, n=18):
        pts = [((cx, cy + r * math.sin(2 * math.pi * i / n), cz + r * math.cos(2 * math.pi * i / n)) if axis == 'x' else (cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), cz)) for i in range(n)]
        s.poly(pts, col, ink, lw)
    def ball(s, x, y, z, r, col, lw=1.0):
        p, d = s.cam.proj((x, y, z))
        if p: rr = s.cam.f * r / d; s.add(d, lambda: s.cv.ell(p[0], p[1], rr, rr, col, INK, lw))
    def person(s, who, x, z, expr='neutral', pose=None, h=1.68):
        p, d = s.cam.proj((x, 0, z))
        if not p: return
        Hpx = s.cam.f * h / d; fn = CHARS[who]
        s.add(d - 0.01, lambda: (fn(s.cv, p[0], p[1], Hpx, expr, pose) if who in ('sarto', 'anto', 'dimas', 'yati') and pose else fn(s.cv, p[0], p[1], Hpx, expr)))
    def line3(s, pts, col, w=1.4, dash=None, depth=0.5):
        P = [s.cam.proj(p) for p in pts]
        for i in range(len(P) - 1):
            if P[i][0] and P[i + 1][0] and (dash is None or (i // dash) % 2 == 0): a, b = P[i][0], P[i + 1][0]; s.add(depth, lambda a=a, b=b: s.cv.line([a, b], w, col))
    def quad_tex(s, quad3, img, depth=None):
        Q = [s.cam.cam(p) for p in quad3]
        if any(q[2] < 0.3 for q in Q): return
        sp = [s.cam.scr(q) for q in Q]; d = depth if depth is not None else sum(q[2] for q in Q) / 4
        def draw(sp=sp):
            S = s.cv.S; dst = [(x * S, y * S) for x, y in sp]; w, h = img.size; src = [(0, 0), (w, 0), (w, h), (0, h)]
            A, B = [], []
            for (X, Y), (x, y) in zip(dst, src):
                A.append([X, Y, 1, 0, 0, 0, -x * X, -x * Y]); B.append(x); A.append([0, 0, 0, X, Y, 1, -y * X, -y * Y]); B.append(y)
            co = np.linalg.solve(np.array(A, float), np.array(B, float)); L = img.convert('RGBA').transform(s.cv.im.size, Image.PERSPECTIVE, tuple(co), Image.BICUBIC)
            m = Image.new('L', s.cv.im.size, 0); ImageDraw.Draw(m).polygon(dst, fill=255); L.putalpha(ImageChops.multiply(L.getchannel('A'), m)); s.cv.im.alpha_composite(L); s.cv.poly(sp, None, INK, 1.4)
        s.add(d, draw)
    def render(s, sky=((168, 208, 236), (250, 236, 208))):
        cv, cam = s.cv, s.cam; hy = cam.horizon_y()
        for y in range(cam.H):   # sky gradient
            t = max(0.0, min(1.0, (y / max(hy, 1))) if hy > 0 else 1.0); col = tuple(int(sky[0][i] + (sky[1][i] - sky[0][i]) * t) for i in range(3)); cv.d.rectangle([0, y * cv.S, cam.W * cv.S, (y + 1) * cv.S], fill=col)
        g = [(-60, 0, -3), (60, 0, -3), (60, 0, 80), (-60, 0, 80)]; Q = cam.clip(g, 0.05)
        if len(Q) >= 3: cv.poly([cam.scr(q) for q in Q], (214, 205, 188), None)
        for i in range(-12, 13):   # paving joints
            for a, b in (((i * 2.0, 0, 0), (i * 2.0, 0, 70)), ((-30, 0, i * 3 + 30), (30, 0, i * 3 + 30))):
                A, B = cam.clip([a, b, b], 0.3)[:2] if len(cam.clip([a, b, b], 0.3)) >= 2 else (None, None)
                if A and B: cv.line([cam.scr(A), cam.scr(B)], 0.8, (190, 180, 164))
        for d, fn in sorted(s.items, key=lambda it: -it[0]): fn()
        # morning mist near the horizon
        L = Image.new('RGBA', cv.im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(L)
        for i in range(60):
            a = int(70 * (1 - abs(i - 30) / 30)); y = (hy - 90 + i * 3) * cv.S; dd.rectangle([0, y, cam.W * cv.S, y + 3 * cv.S], fill=(255, 250, 240, a))
        cv.im.alpha_composite(L); return cv.out()

# ---------------------------------------------------------------- the set, in metres
TARP = [(47, 115, 201), (242, 139, 44)]
def pasar(sc, wall_tex=None, kelapa=True, only=None):
    B = sc.box
    # kios (left), 4 stalls facing +x
    for i, zc in enumerate((7, 12, 17, 22)):
        z0, z1 = zc - 2.0, zc + 2.0; tc = TARP[i % 2]
        B(-8.2, 0, z0, -6.6, 2.4, z1, (230, 215, 185)); B(-6.6, 0, z0 + 0.2, -5.6, 0.95, z1 - 0.2, (170, 120, 70), top=(196, 146, 92))
        sc.poly([(-6.6, 2.6, z0 - 0.1), (-6.6, 2.6, z1 + 0.1), (-4.2, 2.0, z1 + 0.1), (-4.2, 2.0, z0 - 0.1)], tc)
        for k in range(1, 6): sc.poly([(-6.6 + 0, 2.6 - 0, z0 - 0.1 + k * (z1 - z0 + 0.2) / 6 * 1.0), (-6.6, 2.6, z0 - 0.1 + k * (z1 - z0 + 0.2) / 6 + (z1 - z0 + 0.2) / 12), (-4.2, 2.0, z0 - 0.1 + k * (z1 - z0 + 0.2) / 6 + (z1 - z0 + 0.2) / 12), (-4.2, 2.0, z0 - 0.1 + k * (z1 - z0 + 0.2) / 6)], (250, 246, 236), None) if k % 2 == 0 else None
        for j in range(5): sc.ball(-6.0, 1.15, z0 + 0.5 + j * 0.7, 0.28, [(88, 166, 74), (226, 70, 56), (250, 200, 60), (88, 166, 74), (226, 70, 56)][(i + j) % 5])
    # gapura far
    B(-5.6, 0, 27, -4.4, 5.2, 28.2, (232, 214, 180)); B(4.4, 0, 27, 5.6, 5.2, 28.2, (232, 214, 180)); B(-5.9, 5.0, 26.8, 5.9, 5.8, 28.4, (200, 70, 50))
    B(-4.4, 3.6, 27.3, 4.4, 5.0, 27.9, (44, 120, 84)); sc.add(26.0, lambda: sc.cv.text(sc.cam.scr(sc.cam.cam((0, 4.5, 27.3))), 'PASAR KARANG SARI', max(5, sc.cam.f * 0.34 / max(sc.cam.cam((0, 4.5, 27.3))[2], 1)), (250, 245, 225), True, 'mm') if sc.cam.cam((0, 4.5, 27.3))[2] > 3 else None)
    # trees
    for (x, z) in ((-10.5, 28), (9.5, 22), (8.5, 30)):
        B(x - 0.2, 0, z - 0.2, x + 0.2, 2.6, z + 0.2, (120, 84, 56)); sc.ball(x, 3.8, z, 1.7, (92, 160, 84), 1.4); sc.ball(x + 0.9, 3.1, z - 0.3, 1.2, (110, 176, 96), 1.2)
    # pos parkir (right): posts, seng roof, table, stool, chalk wall at the back (x = 6.9)
    for (x, z) in ((4.3, 5.0), (4.3, 7.6), (6.9, 5.0), (6.9, 7.6)): B(x - 0.1, 0, z - 0.1, x + 0.1, 2.3, z + 0.1, (200, 160, 98), lw=1.1)
    B(6.8, 0, 5.0, 6.92, 2.3, 7.6, (156, 112, 70)); sc.poly([(4.1, 2.45, 4.8), (4.1, 2.45, 7.8), (7.1, 2.1, 7.8), (7.1, 2.1, 4.8)], (170, 176, 184)); [sc.line3([(4.1 + k * 0.9, 2.45 - k * 0.1, 4.8), (4.1 + k * 0.9, 2.45 - k * 0.1, 7.8)], (140, 146, 156), 0.8, None, 0.6) for k in range(1, 3)]
    if wall_tex is not None: sc.quad_tex([(6.78, 2.05, 7.45), (6.78, 2.05, 5.15), (6.78, 0.55, 5.15), (6.78, 0.55, 7.45)], wall_tex)
    else: sc.poly([(6.78, 0.55, 5.15), (6.78, 0.55, 7.45), (6.78, 2.05, 7.45), (6.78, 2.05, 5.15)], (35, 64, 58))
    B(4.5, 0, 5.7, 5.4, 0.8, 6.5, (176, 126, 76), top=(206, 156, 104)); B(4.65, 0.8, 5.95, 5.05, 1.12, 6.3, (190, 196, 204)); B(4.0, 0, 7.0, 4.4, 0.45, 7.4, (60, 110, 190))   # table, kaleng, stool
    # motors: ONE row perpendicular to the lane (profile view, front wheel toward -x), 12 motors, Yati's red motor = index 2
    cols = [(46, 90, 160), (60, 60, 66), None, (236, 232, 220), (60, 138, 96), (240, 150, 50), (150, 60, 140), (60, 150, 170), (200, 200, 70), (120, 80, 60), (90, 90, 150), (220, 120, 140)]
    for j in range(12):
        z = 6.2 + j * 0.85; x0 = 0.5; yati = (j == 2); c = (220, 60, 58) if yati else cols[j]
        for xx in (x0 + 0.4, x0 + 1.45): sc.disc(xx, 0.28, z, 0.28, 'z', (40, 38, 46), lw=1.0)
        B(x0 + 0.3, 0.28, z - 0.1, x0 + 1.6, 0.62, z + 0.1, c, lw=1.0); B(x0 + 0.85, 0.62, z - 0.11, x0 + 1.55, 0.74, z + 0.11, (50, 44, 56), lw=0.9)
        B(x0 + 0.22, 0.3, z - 0.1, x0 + 0.42, 1.02, z + 0.1, c, lw=1.0); B(x0 + 0.18, 1.0, z - 0.32, x0 + 0.32, 1.07, z + 0.32, (40, 36, 44), lw=0.9); sc.ball(x0 + 0.12, 0.88, z, 0.07, (255, 240, 170), 0.8)
        if yati and kelapa:
            B(x0 - 0.12, 0.78, z - 0.2, x0 + 0.2, 1.06, z + 0.2, (150, 100, 56), lw=0.9)
            for q in (-0.1, 0.1): sc.ball(x0 + 0.04, 1.18, z + q, 0.13, (143, 190, 92), 0.9)
            sc.ball(x0 + 0.25, 1.16, z + 0.3, 0.16, (255, 212, 59), 1.0)
