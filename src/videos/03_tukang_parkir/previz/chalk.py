"""chalk.py - the hero object: the chalkboard wall of the parking post, 8 funny doodles, one per owner (concept art)."""
import random, math
from previz_lib import *
BOARD = (35, 64, 58); WH = (240, 240, 233); YE = (255, 226, 110); PK = (255, 170, 190); BL = (150, 204, 244); GR = (170, 226, 160)
def doodle(cv, k, cx, cy, u=1.0):
    L = lambda pts, col=WH, w=4.2: cv.line([(cx + x * u, cy + y * u) for x, y in pts], w * u, col)
    E = lambda x, y, rx, ry, col=WH, w=4.2: cv.ell(cx + x * u, cy + y * u, rx * u, ry * u, None, col, w * u)
    A = lambda x, y, rx, ry, a0, a1, col=WH, w=4.2: cv.arc(cx + x * u, cy + y * u, rx * u, ry * u, a0, a1, w * u, col)
    def hatch(x0, y0, x1, y1, col, step=11):
        for i in range(int((x1 - x0 + (y1 - y0)) / step)): L([(x0 + i * step, y1), (x0 + i * step + (y1 - y0), y0)], col, 3.2)
    if k == 0:   # kelapa pakai helm kuning (milik Bu Yati)
        E(0, 28, 74, 78, GR); [cv.dot(cx + x * u, cy + y * u, 4.4 * u, WH) for x, y in ((-24, 24), (24, 24))]; A(0, 52, 26, 18, 20, 160)
        dome = [(cx + 80 * u * math.cos(math.radians(a)), cy + 70 * u * math.sin(math.radians(a))) for a in range(180, 361, 5)]
        cv.clipped(lambda d, S: d.polygon([(x * S, y * S) for x, y in dome], fill=255), lambda d, S: [d.line([((cx - 90 + i * 12) * S, (cy + 4) * S), ((cx - 90 + i * 12 + 72) * S, (cy - 70) * S)], fill=YE + (255,), width=int(3 * S)) for i in range(0, 17)])
        A(0, 0, 80, 70, 180, 360, YE, 5); L([(-80, 4), (80, 4)], YE, 5); L([(-70, 6), (-52, 62)], YE, 3.4); L([(70, 6), (52, 62)], YE, 3.4)
        L([(-3, -74), (-3, -92), (14, -96)], WH, 3.6)
    if k == 1:   # ayam naik motor
        for sx in (-70, 76): E(sx, 78, 34, 34)
        L([(-70, 78), (-20, 38), (36, 38), (76, 78)]); L([(-20, 38), (-34, -2), (-60, -8)]); L([(-34, 38), (20, 38)], WH, 6)
        E(10, -4, 44, 36, WH); E(46, -48, 24, 24, WH); L([(66, -50), (86, -44), (66, -38)], YE, 4.4); A(44, -76, 14, 12, 190, 350, PK, 5); cv.dot(cx + 52 * u, cy - 52 * u, 3.4 * u, WH)
        A(-36, -10, 30, 30, 130, 250, WH, 4); A(-30, -22, 30, 30, 130, 250, WH, 4); L([(-110, 20), (-86, 20)], BL, 3.2); L([(-118, 40), (-92, 40)], BL, 3.2)
    if k == 2:   # pisang berhelm
        outer = [(112 * math.cos(math.radians(t)), -20 + 112 * math.sin(math.radians(t))) for t in range(18, 163, 6)]; inner = [(84 * math.cos(math.radians(t)), -20 + 66 * math.sin(math.radians(t))) for t in range(162, 17, -6)]
        L(outer + inner + [outer[0]], YE, 5); bp = [(cx + x * u, cy + y * u) for x, y in outer + inner]; cv.clipped(lambda d, S: d.polygon([(x * S, y * S) for x, y in bp], fill=255), lambda d, S: [d.line([((cx - 120 + i * 14) * S, (cy + 100) * S), ((cx - 120 + i * 14 + 70) * S, (cy + 20) * S)], fill=YE + (255,), width=int(3 * S)) for i in range(0, 20)]); L([(-106, 14), (-120, -4), (-112, -14)], (190, 150, 80), 6)
        cv.dot(cx - 18 * u, cy + 66 * u, 4.2 * u, WH); cv.dot(cx + 18 * u, cy + 66 * u, 4.2 * u, WH); A(0, 62, 14, 10, 20, 160)
        A(104, 28, 36, 30, 175, 355, BL, 5); L([(68, 30), (140, 30)], BL, 5); L([(78, 34), (84, 60)], BL, 3.2)
    if k == 3:   # sandal jepit terbang
        rot = math.radians(28); sole = [((50 - 14 * math.sin(math.radians(t))) * math.cos(math.radians(t)), 98 * math.sin(math.radians(t))) for t in range(0, 360, 10)]
        R = lambda x, y: (x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot))
        L([R(x, y) for x, y in sole] + [R(*sole[0])], PK, 5); post = R(0, -46); L([post, R(-40, -20)], PK, 6); L([post, R(40, -20)], PK, 6)
        for q in (50, 66, 82): L([R(-26 + (q - 50) * 0.2, q), R(26 - (q - 50) * 0.2, q)], PK, 3.4)
        for sx in (-1, 1):
            for j in range(4): L([(sx * 58, 6 + j * 8), (sx * (110 + j * 16), -34 + j * 22)], WH, 3.6)
    if k == 4:   # ikan bersepeda
        for sx in (-72, 72): E(sx, 70, 36, 36)
        L([(-72, 70), (-16, 24), (50, 24), (72, 70)]); L([(-16, 24), (-30, -2)]); L([(50, 24), (40, -2)])
        E(8, -34, 54, 32, BL); L([(60, -34), (92, -62), (92, -6), (60, -34)], BL, 4.4); cv.dot(cx - 20 * u, cy - 40 * u, 4 * u, WH); A(-22, -32, 18, 12, 20, 150, WH, 3.6)
    if k == 5:   # kucing berdasi
        E(0, -10, 68, 58); L([(-62, -42), (-58, -96), (-20, -62)]); L([(62, -42), (58, -96), (20, -62)])
        for sx in (-26, 26): cv.dot(cx + sx * u, cy - 16 * u, 5 * u, WH)
        L([(-4, 4), (4, 4), (0, 10), (-4, 4)], PK, 4); A(-8, 12, 10, 8, 0, 180); A(8, 12, 10, 8, 0, 180)
        for sy in (-6, 10): L([(-48, sy), (-96, sy - 8)], WH, 3); L([(48, sy), (96, sy - 8)], WH, 3)
        L([(-16, 50), (16, 50), (8, 66), (-8, 66), (-16, 50)], PK, 4.4); L([(-8, 66), (-14, 108), (0, 98), (14, 108), (8, 66)], PK, 4.4)
    if k == 6:   # payung menari
        A(0, 0, 96, 82, 180, 360, BL, 6); L([(-96, 0), (96, 0)], BL, 5)
        for x in (-48, 0, 48): L([(0, -82), (x, 0)], BL, 3.4)
        L([(0, 0), (0, 70), (-14, 92)], WH, 5); L([(0, 70), (-30, 104)], WH, 5); L([(0, 70), (34, 100), (52, 84)], WH, 5); L([(-8, 40), (-36, 24)], WH, 4); L([(8, 40), (44, 18)], WH, 4); cv.dot(cx + 98 * u, cy - 62 * u, 4.4 * u, YE); L([(102, -62), (102, -92), (116, -86)], YE, 3.6)
    if k == 7:   # kodok bertopi
        E(0, 24, 86, 62, GR); E(-40, -34, 22, 22, GR); E(40, -34, 22, 22, GR); [cv.dot(cx + x * u, cy - 34 * u, 5 * u, WH) for x in (-40, 40)]; A(0, 20, 52, 34, 15, 165, WH, 4.4)
        L([(-44, -52), (0, -112), (44, -52), (-44, -52)], YE, 5); L([(-60, -52), (60, -52)], YE, 5)
        cv.dot(cx + 108 * u, cy - 20 * u, 4.4 * u, PK); L([(112, -20), (112, -52), (128, -46)], PK, 3.6)
def chalk_wall(w=1600, h=1000, seed=3):
    cv = Cv(w, h, BOARD, S=2)
    for k in range(8): doodle(cv, k, 205 + (k % 4) * 395, 255 + (k // 4) * 480, 1.12)
    im = cv.out(); rnd = random.Random(seed); from PIL import ImageDraw as D
    L = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = D.Draw(L)
    for _ in range(9000): x, y = rnd.randrange(w), rnd.randrange(h); r = rnd.choice((1, 1, 2)); d.ellipse([x, y, x + r, y + r], fill=BOARD + (rnd.randrange(60, 150),))
    for _ in range(14): x, y = rnd.randrange(w), rnd.randrange(h); d.ellipse([x - 60, y - 26, x + 60, y + 26], fill=(255, 255, 255, 5))
    im = Image.alpha_composite(im.convert('RGBA'), L).convert('RGB'); fr = Image.new('RGB', (w + 60, h + 60), (156, 112, 70)); fr.paste(im, (30, 30)); return fr
if __name__ == '__main__':
    im = chalk_wall(); im.save('/home/claude/animated-shorts-kit/code/out/previz_4_dinding_kapur.png'); print(im.size)
