import sys, math; sys.path.insert(0, '.')
from previz_lib import *
SC = 70; OX, OY = 70, 190; XR, ZR = (-9, 8), (-2, 16.5)
Wc, Hc = 2360, 1640
cv = Cv(Wc, Hc, (247, 243, 234), S=2)
X = lambda x: OX + (x - XR[0]) * SC; Y = lambda z: OY + (ZR[1] - z) * SC
cv.text((60, 36), 'KARCIS DI KEPALA  ·  Denah set, posisi tokoh, jalur kamera', 44, bold=True)
cv.text((60, 98), 'Pelataran Pasar Karang Sari (fiktif), pagi. Meter; x ke kanan, z ke depan (kamera masuk dari bawah). Dipakai langsung saat membangun set.', 21, (90, 80, 100))
cv.rr(X(-9), Y(16.5), X(8), Y(-2), 0, (222, 214, 196), INK, 2)
for z in range(-2, 17, 2): cv.line([(X(-9), Y(z)), (X(8), Y(z))], 0.6, (206, 197, 178))
for x in range(-8, 8, 2): cv.line([(X(x), Y(16.5)), (X(x), Y(-2))], 0.6, (206, 197, 178))
TARP = [(47, 115, 201), (242, 139, 44)]
for i, zc in enumerate((7, 12)):   # kios (kios 3-4 dan gapura di luar denah)
    z0, z1 = zc - 2, zc + 2; cv.rr(X(-8.2), Y(z1), X(-6.6), Y(z0), 0, (230, 215, 185), INK, 1.6); cv.rr(X(-6.6), Y(z1 - .2), X(-5.6), Y(z0 + .2), 0, (176, 126, 76), INK, 1.4)
    cv.poly([(X(-6.6), Y(z1 + .1)), (X(-4.2), Y(z1 + .1)), (X(-4.2), Y(z0 - .1)), (X(-6.6), Y(z0 - .1))], TARP[i % 2] + (), INK, 1.2) if False else cv.rr(X(-6.6), Y(z1 + .1), X(-4.2), Y(z0 - .1), 0, tuple(int(v * .75 + 255 * .25) for v in TARP[i % 2]), INK, 1.2)
    cv.text((X(-7.4), Y(zc)), f'kios {i + 1}', 20, anchor='mm')
cv.text((X(-5.1), Y(7)), 'kelapa muda', 17, (60, 40, 20), True, 'mm')
cv.text((X(-0.5), Y(16.0)), '↑ ke gapura PASAR KARANG SARI (z = 27), kios 3-4, pohon', 20, (120, 70, 50), True, 'mm')
cv.rr(X(4.1), Y(7.8), X(7.1), Y(4.8), 0, (190, 196, 204), INK, 1.4); cv.rr(X(6.78), Y(7.6), X(6.92), Y(5.0), 0, (35, 64, 58), INK, 1.6)
cv.rr(X(4.5), Y(6.5), X(5.4), Y(5.7), 0, (176, 126, 76), INK, 1.2); cv.rr(X(4.0), Y(7.4), X(4.4), Y(7.0), 0, (60, 110, 190), INK, 1.2)
cv.text((X(5.6), Y(8.5)), 'POS PARKIR (bambu + seng)', 21, bold=True, anchor='mm'); cv.text((X(7.25), Y(6.3)), 'dinding kapur', 18, (35, 64, 58), True, 'lm')
cols = [(46, 90, 160), (60, 60, 66), (220, 60, 58), (236, 232, 220), (60, 138, 96), (240, 150, 50), (150, 60, 140), (60, 150, 170), (200, 200, 70), (120, 80, 60), (90, 90, 150), (220, 120, 140)]
for j in range(12):
    z = 6.2 + j * .85; cv.rr(X(.5 + .3), Y(z + .1), X(.5 + 1.6), Y(z - .1), 2, cols[j], INK, 1.1); cv.ell(X(.5 + .4), Y(z), 5, 5, (40, 38, 46), INK, 1); cv.ell(X(.5 + 1.45), Y(z), 5, 5, (40, 38, 46), INK, 1)
cv.ell(X(.5 + .95), Y(7.9), 56, 22, None, (255, 212, 59), 4); cv.line([(X(1.5), Y(7.9) - 22), (X(3.4), Y(9.6))], 1.8, (150, 40, 40)); cv.text((X(7.8), Y(10.2)), 'motor Bu Yati (merah, ke-3)\nhelm kuning + keranjang kelapa', 19, (150, 40, 40), True, 'rm')
cv.text((X(1.3), Y(4.9)), '12 motor, satu baris,\nroda depan ke -x', 16, (60, 50, 70), False, 'mm')
COLS = [(217, 83, 79), (240, 173, 78), (60, 160, 200), (92, 184, 92), (142, 68, 173), (230, 126, 34), (22, 160, 133)]
def arrow(a, b, col=INK, w=2.2):
    cv.line([(X(a[0]), Y(a[1])), (X(b[0]), Y(b[1]))], w, col); ang = math.atan2(Y(b[1]) - Y(a[1]), X(b[0]) - X(a[0]))
    cv.poly([(X(b[0]), Y(b[1])), (X(b[0]) - 11 * math.cos(ang - .45), Y(b[1]) - 11 * math.sin(ang - .45)), (X(b[0]) - 11 * math.cos(ang + .45), Y(b[1]) - 11 * math.sin(ang + .45))], col, col, 1)
PEOPLE = {'S': ((3.45, 6.0), (181, 71, 47), 'Sarto'), 'D': ((2.1, 4.9), (46, 139, 122), 'Dimas'), 'L': ((-1.7, 8.2), (106, 59, 122), 'Lastri'), 'A': ((0.3, 7.4), (142, 44, 62), 'Anto'), 'Y': ((-4.9, 7.0), (127, 183, 126), 'Yati')}
arrow((-1.5, 2.8), (2.0, 4.8), (46, 139, 122), 2.4); arrow((-1.7, 8.2), (4.9, 7.0), (106, 59, 122), 2.4); arrow((0.3, 7.4), (-0.3, 7.7), (142, 44, 62), 2.4); arrow((-4.9, 7.0), (2.9, 8.7), (127, 183, 126), 2.4)
for k, (p, c, nm) in PEOPLE.items():
    cv.ell(X(p[0]), Y(p[1]), 20, 20, c, INK, 1.8); cv.text((X(p[0]), Y(p[1])), k, 22, (255, 255, 255), True, 'mm'); cv.text((X(p[0]) + (30 if k in ('S', 'A') else 0), Y(p[1]) + (-4 if k in ('S', 'A') else (-34 if k in ('L', 'Y') else 34))), nm, 19, bold=True, anchor=('lm' if k in ('S', 'A') else 'mm'))
CAM = [('T1', (1.9, 3.7), (3.5, 6.0)), ('T1', (-2.4, -0.8), (2.6, 11.0)), ('T1', (1.5, 9.2), (3.5, 6.2)), ('T2', (0.0, 1.8), (2.8, 5.4)), ('T2', (-0.6, 4.2), (-1.8, 8.4)), ('T3', (3.0, 4.2), (5.0, 6.6)),
       ('T4', (-2.3, 3.6), (-0.3, 7.2)), ('T4', (-2.0, 4.0), (1.5, 8.5)), ('T4', (1.4, 5.0), (3.0, 7.8)), ('T5', (3.2, 5.2), (6.2, 6.6)), ('T5', (3.4, 6.4), (6.9, 6.4)), ('T6', (3.0, 3.4), (3.6, 8.0)), ('T6', (2.2, 4.6), (3.5, 6.1)), ('T7', (1.9, 3.7), (3.5, 6.0))]
prev = None
for tk, (cx, cz), (lx, lz) in CAM:
    c = COLS[int(tk[1]) - 1]; a = math.atan2(lz - cz, lx - cx); half = math.radians(15.5); L = 2.0
    if not (prev and prev[0] == tk): cv.poly([(X(cx), Y(cz)), (X(cx + L * math.cos(a - half)), Y(cz + L * math.sin(a - half))), (X(cx + L * math.cos(a + half)), Y(cz + L * math.sin(a + half)))], tuple(int(v * .55 + 255 * .45) for v in c), c, 1.4)
    else: cv.line([(X(cx), Y(cz)), (X(cx + 1.0 * math.cos(a)), Y(cz + 1.0 * math.sin(a)))], 2.2, c)
    cv.ell(X(cx), Y(cz), 10, 10, c, INK, 1.4)
    if prev and prev[0] == tk: cv.line([(X(prev[1]), Y(prev[2])), (X(cx), Y(cz))], 1.6, c)
    prev = (tk, cx, cz)
seen = set()
for tk, (cx, cz), _ in CAM:
    if tk not in seen: seen.add(tk); cv.text((X(cx) - 18, Y(cz) + 24), tk, 22, COLS[int(tk[1]) - 1], True, 'mm')
for k, (p, c, nm) in PEOPLE.items():   # people again, on top of the camera wedges
    cv.ell(X(p[0]), Y(p[1]), 20, 20, c, INK, 1.8); cv.text((X(p[0]), Y(p[1])), k, 22, (255, 255, 255), True, 'mm')
    tx = X(p[0]) + (30 if k in ('S', 'A') else 0); ty = Y(p[1]) + (-4 if k in ('S', 'A') else (-34 if k in ('L', 'Y') else 34))
    cv.rr(tx - (0 if k in ('S', 'A') else 44), ty - 13, tx + (80 if k in ('S', 'A') else 44), ty + 13, 6, (247, 243, 234), None); cv.text((tx, ty), nm, 19, bold=True, anchor=('lm' if k in ('S', 'A') else 'mm'))
cv.rr(70, Hc - 150, 70 + 5 * SC, Hc - 140, 0, INK, None); cv.text((70 + 2.5 * SC, Hc - 120), '5 m', 20, anchor='mm')
cv.text((70 + 5 * SC + 40, Hc - 160), 'segitiga = kamera (vertikal 52°) · garis = gerak kamera dalam satu take · lingkaran huruf = tokoh · panah = arah jalan', 20, (90, 80, 100))
# ---- color script
x0 = 1370; cv.text((x0, 150), 'Skrip warna per take (pagi sejuk, aksen kuning)', 30, bold=True)
CS = [('T1 · 0 – 9,5 s', 'hook + Pak Sarto', ['#BFE0F2', '#F6EBD4', '#2F73C9', '#58A64A', '#E8C26A', '#B5472F'], 'kabut tipis, sinar rendah dari kiri; Sarto paling hangat di bingkai'),
      ('T2 · 9,7 – 17 s', 'pembeli protes, kepala pasar curiga', ['#F6EBD4', '#2E8B7A', '#F28B2C', '#6A3B7A', '#B5472F', '#2F73C9'], 'kontras hangat-sejuk: marah (oranye/teal) vs curiga (plum)'),
      ('T3 · 17 – 21,5 s', 'menghitung setoran di pos', ['#8A6A48', '#C9D1D9', '#6A3B7A', '#E8C26A', '#B8D8B0', '#23403A'], 'teduh di bawah atap seng, 15 % lebih gelap; kaleng paling terang'),
      ('T4 · 21,6 – 30 s', 'uji pencurian', ['#8E2C3E', '#C9B27C', '#DC3C3A', '#FFD43B', '#58A64A', '#F6EBD4'], 'aksen kuning helm harus terbaca dari jauh (petunjuk adil)'),
      ('T5 · 30 – 38 s', 'bingung lalu reveal dinding', ['#23403A', '#F0F0E9', '#FFE26E', '#9C7046', '#6A3B7A', '#F6EBD4'], 'berkas cahaya jatuh ke dinding; papan hijau tua sebagai titik terang'),
      ('T6 · 38 – 46 s', 'gambar, pemilik, motor', ['#FFAABE', '#96CCF4', '#AAE2A0', '#FFE26E', '#7FB77E', '#A8742B'], 'warna kapur; garis putus-putus kuning menghubungkan'),
      ('T7 · 46 – 54 s', 'karcis di kepala (callback)', ['#BFE0F2', '#F6EBD4', '#2F73C9', '#58A64A', '#E8C26A', '#B5472F'], 'kembali ke palet T1; bingkai sama, Sarto tersenyum')]
for i, (t, s, chips, note) in enumerate(CS):
    y = 205 + i * 175; cv.rr(x0, y, x0 + 850, y + 150, 14, (255, 252, 246), INK, 1.4); cv.text((x0 + 22, y + 14), t, 26, bold=True); cv.text((x0 + 22, y + 50), s, 21, (90, 80, 100))
    for j, c in enumerate(chips): cv.ell(x0 + 50 + j * 100, y + 104, 26, 26, rgb(c), INK, 1.4); cv.text((x0 + 50 + j * 100, y + 140), c, 13, (90, 80, 100), anchor='mm')
    for j, l in enumerate([note[k:k + 50] for k in range(0, len(note), 50)][:2]): cv.text((x0 + 22 + 0, y + 78) if False else (x0 + 22, y + 76), '', 1) if False else None
    cv.text((x0 + 345, y + 14), '', 1)
    cv.text((x0 + 600, y + 22), 'catatan cahaya:', 17, (90, 80, 100)); 
    words = note.split(); lines = ['']; 
    for w in words:
        if len(lines[-1]) + len(w) > 30: lines.append('')
        lines[-1] += w + ' '
    for j, l in enumerate(lines[:3]): cv.text((x0 + 600, y + 50 + j * 24), l, 18)
out = cv.out(); out.save('/home/claude/animated-shorts-kit/code/out/previz_2_set_denah.png'); print(out.size)
