"""previz_lib.py - 2D concept drawing in the kit's visual language (white ball heads, stick limbs, ink outlines). CONCEPT ART, not the 3D build."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageChops
INK = (36, 23, 38); FACE = (253, 249, 246); SHADE = (235, 231, 238)
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

class Cv:
    def __init__(s, w, h, bg=(247, 243, 234), S=2):
        s.w, s.h, s.S = w, h, S; s.im = Image.new('RGBA', (w * S, h * S), bg + (255,)); s.d = ImageDraw.Draw(s.im)
    def P(s, pts): return [(x * s.S, y * s.S) for x, y in pts]
    def poly(s, pts, fill=None, ink=INK, lw=1.4):
        p = s.P(pts)
        if fill: s.d.polygon(p, fill=fill)
        if ink: s.d.line(p + [p[0]], fill=ink, width=max(1, int(lw * s.S)), joint='curve'); [s.dot(x / s.S, y / s.S, lw / 2, ink) for x, y in p]
    def dot(s, x, y, r, col): s.d.ellipse([(x - r) * s.S, (y - r) * s.S, (x + r) * s.S, (y + r) * s.S], fill=col)
    def ell(s, cx, cy, rx, ry, fill=None, ink=INK, lw=1.4):
        s.d.ellipse([(cx - rx) * s.S, (cy - ry) * s.S, (cx + rx) * s.S, (cy + ry) * s.S], fill=fill, outline=ink, width=max(1, int(lw * s.S)) if ink else 0)
    def line(s, pts, w=1.5, col=INK):
        p = s.P(pts); s.d.line(p, fill=col, width=max(1, int(w * s.S)), joint='curve'); [s.dot(x / s.S, y / s.S, w / 2, col) for x, y in (p[0], p[-1])]
    def rr(s, x0, y0, x1, y1, r, fill=None, ink=INK, lw=1.4):
        s.d.rounded_rectangle([x0 * s.S, y0 * s.S, x1 * s.S, y1 * s.S], radius=r * s.S, fill=fill, outline=ink, width=max(1, int(lw * s.S)) if ink else 0)
    def arc(s, cx, cy, rx, ry, a0, a1, w=1.4, col=INK):
        s.d.arc([(cx - rx) * s.S, (cy - ry) * s.S, (cx + rx) * s.S, (cy + ry) * s.S], a0, a1, fill=col, width=max(1, int(w * s.S)))
    def text(s, xy, t, size, col=(36, 23, 38), bold=False, anchor='la'):
        s.d.text((xy[0] * s.S, xy[1] * s.S), t, font=ImageFont.truetype(FB if bold else FR, int(size * s.S)), fill=col, anchor=anchor)
    def clipped(s, shape_fn, paint_fn):
        """paint_fn(draw, S) draws on a transparent layer; it only shows inside the shape drawn by shape_fn(draw, S) on a mask."""
        m = Image.new('L', s.im.size, 0); shape_fn(ImageDraw.Draw(m), s.S)
        L = Image.new('RGBA', s.im.size, (0, 0, 0, 0)); paint_fn(ImageDraw.Draw(L), s.S)
        L.putalpha(ImageChops.multiply(L.getchannel('A'), m)); s.im.alpha_composite(L)
    def shadow(s, cx, cy, rx, ry, a=60):
        L = Image.new('RGBA', s.im.size, (0, 0, 0, 0)); ImageDraw.Draw(L).ellipse([(cx - rx) * s.S, (cy - ry) * s.S, (cx + rx) * s.S, (cy + ry) * s.S], fill=(40, 30, 50, a)); s.im.alpha_composite(L)
    def out(s): return s.im.resize((s.w, s.h), Image.LANCZOS).convert('RGB')

# ---------------------------------------------------------------- heads
def head_pts(shape, rx, ry, n=60):
    pts = []
    for i in range(n):
        t = 2 * math.pi * i / n; c, sn = math.cos(t), math.sin(t)       # sn > 0 = lower half (chin)
        if shape == 'egg': x = rx * c * (1 - 0.14 * max(sn, 0)); y = ry * 1.08 * sn
        elif shape == 'square': e = 3.0; x = rx * 1.06 * math.copysign(abs(c) ** (2 / e), c); y = ry * 0.97 * math.copysign(abs(sn) ** (2 / e), sn)
        elif shape == 'pear': x = rx * c * (1 + 0.16 * max(sn, 0) - 0.10 * max(-sn, 0)); y = ry * 1.06 * sn
        elif shape == 'wide': x = rx * 1.2 * c; y = ry * 0.95 * sn
        else: x = rx * c; y = ry * sn
        pts.append((x, y))
    return pts

def face(cv, cx, cy, r, expr):
    u = r / 16.0; ex, ey = 6.4 * u, 1.6 * u
    def brow(sx, a, dy=-7.4):   # a>0 : inner end low (angry), a<0 : inner end high (worried)
        x0, x1 = cx + sx * (ex - 3.6 * u), cx + sx * (ex + 3.4 * u); cv.line([(x0, cy + dy * u + a * u), (x1, cy + dy * u - a * u * 0.4)], 1.9 * u)
    eye = lambda sx, k='dot': (cv.ell(cx + sx * ex, cy + ey, 1.8 * u, 2.4 * u, INK, None) if k == 'dot' else
        cv.ell(cx + sx * ex, cy + ey, 2.8 * u, 3.2 * u, FACE, INK, 1.0 * u) or cv.dot(cx + sx * ex, cy + ey, 1.3 * u, INK) if k == 'wide' else
        cv.arc(cx + sx * ex, cy + ey + 1.2 * u, 2.6 * u, 2.2 * u, 200, 340, 1.4 * u) if k == 'happy' else
        (cv.ell(cx + sx * ex, cy + ey, 2.4 * u, 2.2 * u, FACE, INK, 1.0 * u), cv.rr(cx + sx * ex - 2.7 * u, cy + ey - 2.4 * u, cx + sx * ex + 2.7 * u, cy + ey - 0.2 * u, 0.4 * u, (236, 232, 238), INK, 1.0 * u), cv.dot(cx + sx * ex, cy + ey + 0.8 * u, 1.1 * u, INK)))
    my = cy + 10.4 * u
    if expr == 'neutral': eye(-1); eye(1); brow(-1, 0); brow(1, 0); cv.line([(cx - 2.8 * u, my), (cx + 2.8 * u, my)], 1.4 * u)
    elif expr == 'smug': eye(-1, 'lid'); eye(1, 'lid'); brow(-1, 0.3); brow(1, -1.5); cv.line([(cx - 3 * u, my + 0.5 * u), (cx + 1 * u, my + 0.8 * u), (cx + 4.2 * u, my - 1.2 * u)], 1.4 * u)
    elif expr == 'smirk': eye(-1, 'lid'); eye(1, 'lid'); brow(-1, 0.2); brow(1, -1.2); cv.line([(cx - 2.5 * u, my + 0.3 * u), (cx + 0.5 * u, my + 0.9 * u), (cx + 3.8 * u, my - 0.9 * u)], 1.4 * u)
    elif expr == 'angry': eye(-1); eye(1); brow(-1, 1.9); brow(1, 1.9); cv.line([(cx - 3.2 * u, my + 1.2 * u), (cx, my - 0.4 * u), (cx + 3.2 * u, my + 1.2 * u)], 1.5 * u)
    elif expr == 'surprised': eye(-1, 'wide'); eye(1, 'wide'); brow(-1, -0.4, -8.4); brow(1, -0.4, -8.4); cv.ell(cx, my + 0.4 * u, 2.2 * u, 2.8 * u, INK, None)
    elif expr == 'shock': eye(-1, 'wide'); eye(1, 'wide'); brow(-1, -0.8, -9); brow(1, -0.8, -9); cv.ell(cx, my + 1.6 * u, 3.6 * u, 4.6 * u, INK, None); cv.ell(cx, my + 3.2 * u, 1.9 * u, 1.4 * u, (214, 96, 110), None)
    elif expr == 'worried': eye(-1); eye(1); brow(-1, -1.5); brow(1, -1.5); cv.line([(cx - 3.2 * u, my + 0.8 * u), (cx - 1 * u, my - 0.4 * u), (cx + 1 * u, my + 0.8 * u), (cx + 3.2 * u, my - 0.4 * u)], 1.3 * u); cv.ell(cx + 12 * u, cy - 3 * u, 1.5 * u, 2.2 * u, (130, 200, 245), INK, 0.7 * u)
    elif expr in ('proud', 'happy'): eye(-1, 'happy'); eye(1, 'happy'); brow(-1, -0.6, -7.6); brow(1, -0.6, -7.6); cv.arc(cx, my - 1.5 * u, 4.6 * u, 3.6 * u, 15, 165, 1.5 * u)

def head(cv, cx, cy, r, shape='round', expr='neutral', rxk=1.0):
    pts = [(cx + x * rxk, cy + y) for x, y in head_pts(shape, r, r)]
    cv.poly(pts, FACE, INK, r * 0.085)
    cv.clipped(lambda d, S: d.polygon([(x * S, y * S) for x, y in pts], fill=255), lambda d, S: d.ellipse([(cx - r * 1.6 * rxk) * S, (cy + r * 0.80) * S, (cx + r * 1.6 * rxk) * S, (cy + r * 1.8) * S], fill=SHADE + (255,)))
    cv.poly(pts, None, INK, r * 0.085); face(cv, cx, cy, r, expr)

# ---------------------------------------------------------------- shared body parts
def legs(cv, cx, gy, u, hip=5.0, spread=7.0, shoe=(60, 50, 60), ft=4.6, top=36):
    for sx in (-1, 1):
        cv.line([(cx + sx * hip * u, gy - top * u), (cx + sx * spread * u, gy - 2.2 * u)], 2.7 * u)
        cv.ell(cx + sx * (spread + 1.5) * u, gy - 1.2 * u, ft * u, 2.2 * u, shoe, INK, 1.0 * u)
def arms(cv, cx, sy, u, tw, l=((7, 26), (9, 36)), r=((7, 26), (9, 36)), w=2.5, hand=3.2):
    for sx, a in ((-1, l), (1, r)):
        pts = [(cx + sx * tw / 2 * 0.92, sy)] + [(cx + sx * (tw / 2 + dx) * 1.0, sy + dy * u) for dx, dy in [(p[0] * u / u, p[1]) for p in a]]
        pts = [(x, y) for x, y in pts]; cv.line(pts, w * u); cv.dot(pts[-1][0], pts[-1][1], hand * u, INK)
def bean(cv, x0, y0, x1, y1, top, bot=None, waist=None, rad=None, lw=1.5, pattern=None):
    rad = rad or (x1 - x0) * 0.45; waist = waist if waist is not None else y1 + 1
    shape = lambda d, S: d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=rad * S, fill=255)
    def paint(d, S):
        d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=top + (255,))
        if bot: d.rectangle([x0 * S, waist * S, x1 * S, y1 * S], fill=bot + (255,))
        if pattern: pattern(d, S)
    cv.clipped(shape, paint); cv.rr(x0, y0, x1, y1, rad, None, INK, lw)

# ---------------------------------------------------------------- arms (override: points relative to the shoulders, in u)
def arms(cv, cx, sy, u, tw, l, r, w=2.5, hand=3.2):
    for sx, a in ((-1, l), (1, r)):
        pts = [(cx + sx * tw / 2 * 0.9, sy)] + [(cx + sx * (tw / 2 + dx * u), sy + dy * u) for dx, dy in a]
        cv.line(pts, w * u); cv.dot(pts[-1][0], pts[-1][1], hand * u, INK)

# ---------------------------------------------------------------- 1 SARTO  (tukang parkir; caping + kaus bata + sarung kotak hijau tua + handuk)
def sarto_head(cv, cx, hy, u, expr):
    head(cv, cx, hy, 16 * u, 'egg', expr)
    by = hy - 14 * u; jer = (232, 194, 106); dk = (199, 154, 61)
    cv.poly([(cx - 31 * u, by), (cx + 1 * u, by - 26 * u), (cx + 31 * u, by)], jer, INK, 1.5 * u)
    for t in (0.30, 0.55, 0.78):
        y = by - t * 26 * u; hw = 31 * u * (1 - t) * 0.98; cv.arc(cx + 0.5 * u, y + 1.2 * u, hw, 2.2 * u, 20, 160, 1.1 * u, dk)
    cv.ell(cx, by, 34 * u, 6 * u, (222, 180, 90), INK, 1.5 * u); cv.arc(cx, by + 0.4 * u, 29 * u, 4.2 * u, 15, 165, 1.0 * u, dk)
    for sx in (-1, 1): cv.line([(cx + sx * 20 * u, by + 3.5 * u), (cx + sx * 9 * u, hy + 13 * u)], 0.9 * u)
def sarto(cv, cx, gy, H, expr='neutral', pose='shrug'):
    u = H / 100; cv.shadow(cx, gy, 20 * u, 3.2 * u); legs(cv, cx, gy, u, shoe=(70, 120, 80))
    tw = 21 * u; bean(cv, cx - tw / 2, gy - 68 * u, cx + tw / 2, gy - 36 * u, rgb('#B5472F'))
    w0, w1, yt, yb = 25 * u, 32 * u, gy - 50 * u, gy - 17 * u; sp = [(cx - w0 / 2, yt), (cx + w0 / 2, yt), (cx + w1 / 2, yb), (cx - w1 / 2, yb)]
    def chk(d, S):
        d.polygon([(x * S, y * S) for x, y in sp], fill=(47, 93, 58, 255))
        for i in range(-2, 9):
            d.line([((cx - 20 * u + i * 4.6 * u) * S, (yt - 1 * u) * S), ((cx - 20 * u + i * 4.6 * u) * S, (yb + 1 * u) * S)], fill=(92, 150, 100, 255), width=int(1.2 * u * S))
            d.line([((cx - 20 * u) * S, (yt + i * 4.2 * u) * S), ((cx + 20 * u) * S, (yt + i * 4.2 * u) * S)], fill=(28, 62, 38, 255), width=int(1.4 * u * S))
    cv.clipped(lambda d, S: d.polygon([(x * S, y * S) for x, y in sp], fill=255), chk); cv.poly(sp, None, INK, 1.5 * u)
    cv.ell(cx + 8 * u, yt + 1.5 * u, 2.6 * u, 2.6 * u, (47, 93, 58), INK, 1.0 * u)
    cv.poly([(cx - 11 * u, gy - 70 * u), (cx - 3 * u, gy - 70 * u), (cx - 6 * u, gy - 46 * u), (cx - 15 * u, gy - 48 * u)], (250, 250, 247), INK, 1.2 * u)
    for k in (0, 1): cv.line([(cx - 14.4 * u + k * 1.8 * u, gy - 52 * u + k * 0.4 * u), (cx - 7.2 * u + k * 1.4 * u, gy - 50.6 * u)], 1.0 * u, (70, 118, 176))
    arms(cv, cx, gy - 63 * u, u, tw, [(7, 9), (14, 3)], [(7, 9), (14, 3)]) if pose == 'shrug' else arms(cv, cx, gy - 63 * u, u, tw, [(3, 12), (4, 25)], [(3, 12), (4, 25)])
    sarto_head(cv, cx, gy - 82 * u, u, expr)

# ---------------------------------------------------------------- 2 LASTRI (kepala pasar; kerudung plum + kacamata bulat + tanda pengenal + papan jepit)
def lastri_head(cv, cx, hy, u, expr, hood=(106, 59, 122), glasses=True, band=(84, 45, 98)):
    cv.ell(cx, hy + 1 * u, 22 * u, 21.5 * u, hood, INK, 1.5 * u)
    head(cv, cx, hy + 1 * u, 15.5 * u, 'round', expr)
    cv.arc(cx, hy + 1 * u, 15.6 * u, 15.6 * u, 195, 345, 3.2 * u, band)
    if glasses:
        for sx in (-1, 1): cv.ell(cx + sx * 6.4 * u, hy + 2.6 * u, 5.0 * u, 5.0 * u, None, INK, 1.2 * u)
        cv.line([(cx - 1.4 * u, hy + 2.2 * u), (cx + 1.4 * u, hy + 2.2 * u)], 1.1 * u)
def lastri(cv, cx, gy, H, expr='neutral', hood=(106, 59, 122), top=(242, 236, 221), skirt=(74, 48, 96), clip=True, bag=False, glasses=True):
    u = H / 100; cv.shadow(cx, gy, 22 * u, 3.4 * u)
    for sx in (-1, 1): cv.ell(cx + sx * 7 * u, gy - 1.2 * u, 4.6 * u, 2.2 * u, (60, 50, 60), INK, 1.0 * u)
    sp = [(cx - 13 * u, gy - 50 * u), (cx + 13 * u, gy - 50 * u), (cx + 21 * u, gy - 3.5 * u), (cx - 21 * u, gy - 3.5 * u)]; cv.poly(sp, skirt, INK, 1.5 * u)
    for k in (-1, 0, 1): cv.line([(cx + k * 6 * u, gy - 47 * u), (cx + k * 11 * u, gy - 6 * u)], 0.9 * u, (50, 30, 70))
    tw = 25 * u; bean(cv, cx - tw / 2, gy - 69 * u, cx + tw / 2, gy - 44 * u, top)
    cv.poly([(cx - 13 * u, gy - 76 * u), (cx + 13 * u, gy - 76 * u), (cx + 26 * u, gy - 58 * u), (cx + 15 * u, gy - 51 * u), (cx - 15 * u, gy - 51 * u), (cx - 26 * u, gy - 58 * u)], hood, INK, 1.5 * u)
    cv.line([(cx - 5 * u, gy - 67 * u), (cx, gy - 56 * u), (cx + 5 * u, gy - 67 * u)], 1.0 * u, (42, 157, 143)); cv.rr(cx - 4 * u, gy - 56 * u, cx + 4 * u, gy - 46 * u, 0.8 * u, (255, 255, 255), INK, 1.0 * u); cv.rr(cx - 2.6 * u, gy - 54.6 * u, cx + 2.6 * u, gy - 50 * u, 0.4 * u, (176, 150, 120), None)
    if clip:
        cv.line([(cx - 17 * u, gy - 61 * u), (cx - 4 * u, gy - 52 * u), (cx + 12 * u, gy - 57 * u)], 2.5 * u); cv.line([(cx + 17 * u, gy - 61 * u), (cx + 4 * u, gy - 51 * u), (cx - 12 * u, gy - 56 * u)], 2.5 * u)
        cv.dot(cx + 12 * u, gy - 57 * u, 3.1 * u, INK); cv.dot(cx - 12 * u, gy - 56 * u, 3.1 * u, INK)
        cv.rr(cx - 3 * u, gy - 64 * u, cx + 12 * u, gy - 44 * u, 1.2 * u, (176, 125, 70), INK, 1.2 * u); cv.rr(cx - 1.2 * u, gy - 61 * u, cx + 10.2 * u, gy - 45.4 * u, 0.4 * u, (252, 250, 244), INK, 0.7 * u)
        for k in range(4): cv.line([(cx - 0.2 * u, gy - 58 * u + k * 3.2 * u), (cx + 8.5 * u, gy - 58 * u + k * 3.2 * u)], 0.6 * u, (150, 140, 160))
    if bag:
        cv.line([(cx + 17 * u, gy - 61 * u), (cx + 24 * u, gy - 44 * u)], 2.5 * u); cv.poly([(cx + 20 * u, gy - 44 * u), (cx + 33 * u, gy - 44 * u), (cx + 35 * u, gy - 22 * u), (cx + 18 * u, gy - 22 * u)], (222, 70, 60), INK, 1.2 * u)
    lastri_head(cv, cx, gy - 78 * u, u, expr, hood, glasses)

# ---------------------------------------------------------------- 3 ANTO (satpam; topi rimba krem + polo marun + kargo khaki + peluit)
def anto_head(cv, cx, hy, u, expr):
    r = 17 * u; cr = (233, 223, 196); dk = (190, 176, 140)
    cv.ell(cx, hy - 9.5 * u, 27 * u, 5 * u, (221, 210, 180), INK, 1.5 * u)
    head(cv, cx, hy, r, 'square', expr)
    for sx in (-1, 1): cv.rr(cx + sx * 17.3 * u - 1.2 * u, hy - 3 * u, cx + sx * 17.3 * u + 1.2 * u, hy + 6 * u, 0.5 * u, (50, 36, 34), None)
    cv.poly([(cx - 15 * u, hy - 9 * u), (cx - 12 * u, hy - 24 * u), (cx + 12 * u, hy - 24 * u), (cx + 15 * u, hy - 9 * u)], cr, INK, 1.5 * u); cv.ell(cx, hy - 24 * u, 12 * u, 2.4 * u, (243, 236, 214), INK, 1.2 * u)
    cv.arc(cx, hy - 9.4 * u, 27 * u, 6 * u, 10, 170, 1.5 * u, INK); cv.arc(cx, hy - 8.2 * u, 24 * u, 5 * u, 12, 168, 0.9 * u, dk)
    cv.line([(cx - 14 * u, hy - 15 * u), (cx + 14 * u, hy - 15 * u)], 0.9 * u, dk)
    for sx in (-1, 1): cv.line([(cx + sx * 24 * u, hy - 8 * u), (cx + sx * 12 * u, hy + 15 * u)], 0.9 * u); cv.dot(cx + sx * 12 * u, hy + 15 * u, 1.2 * u, INK)
def anto(cv, cx, gy, H, expr='neutral', pose='idle'):
    u = H / 100; cv.shadow(cx, gy, 22 * u, 3.4 * u)
    for sx in (-1, 1): cv.line([(cx + sx * 6 * u, gy - 34 * u), (cx + sx * 8 * u, gy - 3 * u)], 2.9 * u); cv.ell(cx + sx * 9.5 * u, gy - 1.6 * u, 6 * u, 3 * u, (62, 44, 36), INK, 1.0 * u)
    tw = 32 * u; bean(cv, cx - tw / 2, gy - 69 * u, cx + tw / 2, gy - 33 * u, rgb('#8E2C3E'), (201, 178, 124), gy - 49 * u, 12 * u)
    for sx in (-1, 1): cv.rr(cx + sx * 10 * u - 4.5 * u, gy - 46 * u, cx + sx * 10 * u + 4.5 * u, gy - 38 * u, 1 * u, (190, 165, 112), INK, 0.9 * u)
    cv.line([(cx - tw / 2 + 1 * u, gy - 49 * u), (cx + tw / 2 - 1 * u, gy - 49 * u)], 1.6 * u, (70, 52, 40))
    cv.poly([(cx - 6 * u, gy - 69 * u), (cx, gy - 62 * u), (cx + 6 * u, gy - 69 * u)], (240, 232, 220), INK, 1.0 * u); cv.dot(cx, gy - 58 * u, 0.9 * u, (240, 232, 220)); cv.dot(cx, gy - 54 * u, 0.9 * u, (240, 232, 220))
    cv.line([(cx - 3 * u, gy - 68 * u), (cx + 7 * u, gy - 58 * u)], 0.9 * u, (248, 248, 244)); cv.ell(cx + 7.5 * u, gy - 56.6 * u, 3.4 * u, 2.2 * u, (242, 194, 48), INK, 1.0 * u)
    arms(cv, cx, gy - 63 * u, u, tw, [(3, 12), (4, 25)], [(3, 12), (4, 25)], w=3.4, hand=3.6) if pose == 'idle' else arms(cv, cx, gy - 63 * u, u, tw, [(3, 12), (4, 25)], [(8, 6), (16, 2)], w=3.4, hand=3.6)
    anto_head(cv, cx, gy - 80 * u, u, expr)

# ---------------------------------------------------------------- 4 YATI (penjual kelapa muda; rambut ikal + kaus garis + jarik batik + tas pinggang)
def yati_head(cv, cx, hy, u, expr):
    r = 15 * u; hair = (42, 26, 22)
    for i in range(14):
        t = math.radians(190 + i * 11.5); cv.ell(cx + 21 * u * math.cos(t), hy + 18 * u * math.sin(t) + 1 * u, 6.2 * u, 6.2 * u, hair, INK, 1.2 * u)
    head(cv, cx, hy, r, 'wide', expr)
    for i in range(7): cv.ell(cx + (i - 3) * 5.6 * u, hy - 14 * u + abs(i - 3) * 0.9 * u, 5.4 * u, 5 * u, hair, INK, 1.2 * u)
def yati(cv, cx, gy, H, expr='neutral', pose='idle'):
    u = H / 100; cv.shadow(cx, gy, 23 * u, 3.4 * u)
    for sx in (-1, 1): cv.ell(cx + sx * 8 * u, gy - 1.2 * u, 5.2 * u, 2.3 * u, (232, 180, 70), INK, 1.0 * u)
    tw = 31 * u
    def stripes(d, S):
        for i in range(0, 14): d.rectangle([(cx - tw / 2) * S, (gy - 69 * u + i * 4.6 * u) * S, (cx + tw / 2) * S, (gy - 69 * u + i * 4.6 * u + 2.3 * u) * S], fill=(243, 231, 207, 255))
    bean(cv, cx - tw / 2, gy - 69 * u, cx + tw / 2, gy - 36 * u, (127, 183, 126), None, None, 13 * u, pattern=stripes)
    sp = [(cx - 15 * u, gy - 48 * u), (cx + 15 * u, gy - 48 * u), (cx + 19 * u, gy - 9 * u), (cx - 19 * u, gy - 9 * u)]
    def batik(d, S):
        d.polygon([(x * S, y * S) for x, y in sp], fill=(168, 116, 43, 255))
        for i in range(-6, 9):
            d.line([((cx - 24 * u + i * 6 * u) * S, (gy - 50 * u) * S), ((cx - 24 * u + i * 6 * u + 20 * u) * S, (gy - 8 * u) * S)], fill=(112, 70, 24, 255), width=int(1.1 * u * S))
            d.line([((cx - 24 * u + i * 6 * u + 20 * u) * S, (gy - 50 * u) * S), ((cx - 24 * u + i * 6 * u) * S, (gy - 8 * u) * S)], fill=(112, 70, 24, 255), width=int(1.1 * u * S))
        for i in range(0, 5):
            for j in range(0, 4): d.ellipse([(cx - 14 * u + i * 7 * u) * S, (gy - 44 * u + j * 9 * u) * S, (cx - 12 * u + i * 7 * u) * S, (gy - 42 * u + j * 9 * u) * S], fill=(243, 231, 207, 255))
    cv.clipped(lambda d, S: d.polygon([(x * S, y * S) for x, y in sp], fill=255), batik); cv.poly(sp, None, INK, 1.5 * u)
    cv.line([(cx - 16 * u, gy - 48 * u), (cx + 16 * u, gy - 48 * u)], 1.4 * u, (110, 36, 36)); cv.rr(cx + 8 * u, gy - 49 * u, cx + 19 * u, gy - 39 * u, 1.2 * u, (150, 40, 40), INK, 1.0 * u)
    arms(cv, cx, gy - 63 * u, u, tw, [(3, 12), (4, 25)], [(5, 9), (9, 17)], w=2.6, hand=3.2)
    cv.ell(cx + 33 * u, gy - 52 * u, 7.5 * u, 8 * u, (143, 190, 92), INK, 1.3 * u); cv.ell(cx + 33 * u, gy - 58.5 * u, 4 * u, 1.8 * u, (214, 232, 170), INK, 0.9 * u); cv.dot(cx + 28.5 * u, gy - 46 * u, 3.2 * u, INK)
    yati_head(cv, cx, gy - 71 * u, u, expr)

# ---------------------------------------------------------------- 5 DIMAS (pembeli; topi baseball terbalik + flanel kotak teal + jeans + tas selempang)
def dimas_head(cv, cx, hy, u, expr):
    r = 14.5 * u
    head(cv, cx, hy, r, 'pear', expr)
    top = [(cx + 15.4 * u * math.cos(math.radians(a)), hy - 7 * u + 15 * u * math.sin(math.radians(a))) for a in range(180, 361, 6)]
    cv.poly(top + [(cx + 15.4 * u, hy - 5.2 * u), (cx - 15.4 * u, hy - 5.2 * u)], (242, 139, 44), INK, 1.5 * u)
    cv.line([(cx - 15.4 * u, hy - 5.4 * u), (cx + 15.4 * u, hy - 5.4 * u)], 1.5 * u); cv.dot(cx, hy - 22 * u, 1.5 * u, (200, 100, 20))
    cv.rr(cx - 4.5 * u, hy - 8.5 * u, cx + 4.5 * u, hy - 4.4 * u, 0.8 * u, (204, 106, 24), INK, 0.9 * u); cv.line([(cx - 2 * u, hy - 6.5 * u), (cx + 2 * u, hy - 6.5 * u)], 0.7 * u, (250, 220, 160))
    cv.poly([(cx + 14.5 * u, hy - 11 * u), (cx + 27 * u, hy - 8 * u), (cx + 15 * u, hy - 5.5 * u)], (232, 120, 30), INK, 1.2 * u)
def dimas(cv, cx, gy, H, expr='neutral', pose='point'):
    u = H / 100; cv.shadow(cx, gy, 19 * u, 3 * u); legs(cv, cx, gy, u, shoe=(235, 235, 232), top=38)
    tw = 22 * u
    def plaid(d, S):
        for i in range(-1, 8): d.line([((cx - tw / 2 + i * 4.4 * u) * S, (gy - 70 * u) * S), ((cx - tw / 2 + i * 4.4 * u) * S, (gy - 34 * u) * S)], fill=(30, 66, 60, 255), width=int(1.5 * u * S))
        for i in range(0, 10): d.line([((cx - tw / 2) * S, (gy - 70 * u + i * 4.2 * u) * S), ((cx + tw / 2) * S, (gy - 70 * u + i * 4.2 * u) * S)], fill=(30, 66, 60, 255), width=int(1.5 * u * S))
        for i in range(0, 5): d.line([((cx - tw / 2 + 2.2 * u + i * 8.8 * u) * S, (gy - 70 * u) * S), ((cx - tw / 2 + 2.2 * u + i * 8.8 * u) * S, (gy - 34 * u) * S)], fill=(120, 196, 176, 255), width=int(0.7 * u * S))
    bean(cv, cx - tw / 2, gy - 70 * u, cx + tw / 2, gy - 34 * u, (46, 139, 122), (63, 95, 143), gy - 49 * u, 9 * u, pattern=plaid)
    cv.line([(cx - 9 * u, gy - 69 * u), (cx + 10 * u, gy - 38 * u)], 2.2 * u, (72, 52, 40)); cv.rr(cx + 8 * u, gy - 46 * u, cx + 21 * u, gy - 34 * u, 1.4 * u, (105, 80, 55), INK, 1.1 * u)
    arms(cv, cx, gy - 64 * u, u, tw, [(5, 10), (3, 19)], [(10, 0), (25, -7)]) if pose == 'point' else arms(cv, cx, gy - 64 * u, u, tw, [(3, 12), (4, 25)], [(3, 12), (4, 25)])
    dimas_head(cv, cx, gy - 88 * u, u, expr)

# ---------------------------------------------------------------- extras (figuran)
def kuli(cv, cx, gy, H, expr='neutral'):
    u = H / 100; cv.shadow(cx, gy, 20 * u, 3.2 * u); legs(cv, cx, gy, u, shoe=(90, 80, 70))
    tw = 28 * u; bean(cv, cx - tw / 2, gy - 69 * u, cx + tw / 2, gy - 36 * u, (107, 123, 140), (214, 199, 160), gy - 48 * u, 11 * u)
    cv.poly([(cx - 4 * u, gy - 84 * u), (cx + 26 * u, gy - 86 * u), (cx + 28 * u, gy - 64 * u), (cx - 2 * u, gy - 62 * u)], (232, 222, 192), INK, 1.4 * u)
    for k in range(3): cv.line([(cx + (4 + k * 8) * u, gy - 85 * u), (cx + (6 + k * 8) * u, gy - 63 * u)], 0.8 * u, (176, 160, 120))
    arms(cv, cx, gy - 64 * u, u, tw, [(3, 12), (4, 25)], [(10, -2), (16, -14)], w=3.2, hand=3.4)
    head(cv, cx, gy - 80 * u, 16 * u, 'square', expr)
    cv.poly([(cx - 17 * u, gy - 91 * u), (cx + 17 * u, gy - 91 * u), (cx + 16 * u, gy - 84 * u), (cx - 16 * u, gy - 84 * u)], (250, 250, 247), INK, 1.2 * u)
    for k in range(3): cv.line([(cx - 12 * u + k * 12 * u, gy - 91 * u), (cx - 12 * u + k * 12 * u, gy - 84 * u)], 1.2 * u, (70, 118, 176))
def ibu(cv, cx, gy, H, expr='neutral'):
    lastri(cv, cx, gy, H, expr, hood=(214, 120, 52), top=(246, 236, 214), skirt=(150, 96, 52), clip=False, bag=True, glasses=False)

CHARS = {'sarto': sarto, 'lastri': lastri, 'anto': anto, 'yati': yati, 'dimas': dimas, 'kuli': kuli, 'ibu': ibu}
HEADS = {'sarto': sarto_head, 'lastri': lastri_head, 'anto': anto_head, 'yati': yati_head, 'dimas': dimas_head}
