import sys; sys.path.insert(0, '.')
from previz_3d import *
from chalk import chalk_wall, doodle, BOARD
import textwrap
W, H = 330, 587
WALL = chalk_wall(1600, 1000)
def scene(pos, look, fn, kelapa=True, wall=True, fov=52):
    sc = Scene(Cam(pos, look, W, H, fov)); pasar(sc, WALL if wall else None, kelapa); fn(sc); return sc.render()
def ecu_kaleng():
    cv = Cv(W, H, (222, 196, 150), S=2); cv.rr(-10, 340, W + 10, H + 10, 0, (176, 126, 76), None)
    for i in range(7): cv.line([(0, 360 + i * 34), (W, 350 + i * 34)], 1.0, (150, 104, 60))
    cv.rr(70, 190, 262, 400, 20, (196, 202, 210), INK, 3); cv.rr(70, 190, 262, 232, 16, (172, 178, 188), INK, 3)
    cv.rr(92, 262, 240, 352, 6, (252, 248, 236), INK, 2.4); cv.text((166, 284), 'SETORAN', 22, bold=True, anchor='mm'); cv.text((166, 326), 'Rp90.000', 30, (150, 40, 40), True, 'mm')
    for i, c in enumerate([(102, 178, 98), (236, 220, 170), (102, 178, 98)]): cv.rr(40 + i * 26, 120 - i * 10 + 40, 150 + i * 26, 168 - i * 10 + 40, 3, c, INK, 1.6)
    cv.line([(250, 20), (214, 120), (172, 160)], 11, INK); cv.dot(170, 162, 14, INK); return cv.out()
def ecu_doodle(k):
    cv = Cv(W, H, BOARD, S=2); doodle(cv, k, W / 2, H / 2 - 10, 1.0); im = cv.out(); fr = Image.new('RGB', (W, H), (156, 112, 70)); fr.paste(im.crop((10, 10, W - 10, H - 10)), (10, 10)); return fr
def cu_bust(who, expr, bg_col=(235, 224, 200)):
    cv = Cv(W, H, bg_col, S=2); cv.rr(0, 420, W, H, 0, (206, 196, 176), None)
    cv.rr(40, 60, 290, 430, 0, (206, 190, 150), None); HEADS[who](cv, W / 2, 250, 8.0, expr); return cv.out()
P = []   # (id, time, narration, camera note, image)
P.append(('T1a', '0,0 s', 'Satu tukang parkir, nol karcis, nol motor hilang.', 'MS sudut rendah, push pelan; wajah di atas 60 %', scene((1.9, 0.75, 3.7), (3.5, 1.2, 6.0), lambda sc: sc.person('sarto', 3.45, 6.0, 'smug', 'shrug'))))
P.append(('T1b', '4,2 s', 'Kok bisa? (kamera naik dan mundur: 12 motor, pos, gapura)', 'WS tinggi, pull-back + crane; dinding kapur gelap di pos (petunjuk)', scene((-2.4, 3.6, -0.8), (2.6, 0.9, 11.0), lambda sc: sc.person('sarto', 3.45, 6.0, 'neutral', 'shrug'))))
P.append(('T1c', '7,0 s', 'Namanya Pak Sarto.', 'arc ke sisi lain; MS, senyum tipis', scene((1.5, 1.15, 9.2), (3.5, 1.2, 6.2), lambda sc: sc.person('sarto', 3.45, 6.2, 'neutral', 'idle'))))
P.append(('T2a', '9,7 s', 'Pembeli protes: "Mana karcisnya, Pak?"', 'dua-shot MS, arc; Dimas menunjuk, Sarto mengangkat bahu', scene((0.0, 1.3, 1.8), (2.8, 1.15, 5.4), lambda sc: (sc.person('sarto', 3.55, 5.9, 'smug', 'shrug'), sc.person('dimas', 2.1, 4.9, 'angry', 'point')))))
P.append(('T2b', '14 s', 'Kepala pasar curiga: uangnya pasti masuk kantong sendiri.', 'kamera menyeberang ke kiri; MS Lastri, tangan bersilang', scene((-0.6, 1.25, 4.2), (-1.8, 1.2, 8.4), lambda sc: (sc.person('lastri', -1.7, 8.2, 'smirk'), sc.person('sarto', 3.45, 6.0, 'neutral', 'idle'), sc.person('dimas', 0.9, 5.2, 'angry', 'point')))))
P.append(('T3a', '17 s', 'Ia hitung setoran.', 'CU di meja pos; Lastri menghitung uang', scene((3.0, 1.4, 4.2), (5.0, 1.1, 6.6), lambda sc: sc.person('lastri', 5.0, 7.1, 'neutral'), fov=56)))
P.append(('T3b', '19 s', 'Tiga puluh motor, sembilan puluh ribu. Pas.', 'ECU kaleng dan label "Rp90.000"; push-in', ecu_kaleng()))
P.append(('T4a', '21,6 s', 'Lalu ia menyuruh Anto pura-pura mencuri motor Bu Yati.', 'dua-shot MS: Lastri berbisik ke Anto', scene((-2.3, 1.2, 3.6), (-0.3, 1.2, 7.2), lambda sc: (sc.person('lastri', -0.9, 7.0, 'smirk'), sc.person('anto', 0.3, 7.4, 'smirk', 'idle')))))
P.append(('T4b', '24 s', '(Anto mengendap ke motor merah Bu Yati: helm kuning + kelapa)', 'WS rendah mengikuti Anto; petunjuk T2 terlihat jelas', scene((-2.2, 1.5, 4.2), (1.0, 0.9, 8.4), lambda sc: (sc.person('anto', -0.1, 7.6, 'smirk', 'idle'), sc.person('sarto', 3.45, 6.0, 'neutral', 'idle')))))
P.append(('T4c', '26 s', 'Pak Sarto langsung menahannya: "Itu motor Bu Yati. Dia belum keluar."', 'MS arc; tangan Sarto di bahu Anto, Anto berkeringat', scene((1.4, 1.2, 5.0), (3.0, 1.2, 7.8), lambda sc: (sc.person('sarto', 3.5, 7.7, 'proud', 'point'), sc.person('anto', 2.6, 7.9, 'worried', 'idle')), fov=56)))
P.append(('T5a', '30,4 s', 'Kepala pasar bingung. Tak ada catatan di mana pun.', 'CU Lastri menggaruk kepala; lalu ECU meja kosong', cu_bust('lastri', 'worried')))
P.append(('T5b', '34,4 s', 'Lalu ia lihat dinding pos.', 'push-in menuju pos; dinding gelap, berkas cahaya', scene((3.2, 1.4, 5.2), (6.2, 1.3, 6.6), lambda sc: sc.person('lastri', 3.1, 5.4, 'surprised', 'idle') if False else None, wall=False)))
P.append(('T5c', '36 s', 'Penuh gambar konyol.', 'reveal: dolly ke samping, dinding kapur penuh gambar', scene((3.4, 1.35, 6.4), (6.9, 1.35, 6.4), lambda sc: sc.person('lastri', 4.6, 5.5, 'shock'), fov=58)))
P.append(('T6a', '37,9 s', 'Kelapa pakai helm kuning.', 'ECU gambar kelapa (benda utama; pop kapur)', ecu_doodle(0)))
def dotted(sc):
    sc.person('yati', 2.9, 8.7, 'happy', 'idle'); w = (6.8, 1.4, 6.3); y = (2.9, 1.5, 8.7); m = (0.6, 1.1, 7.9)
    pts = [tuple(w[i] + (y[i] - w[i]) * t / 12 + (0.5 * math.sin(math.pi * t / 12) if i == 1 else 0) for i in range(3)) for t in range(13)] + [tuple(y[i] + (m[i] - y[i]) * t / 8 for i in range(3)) for t in range(1, 9)]
    sc.line3(pts, (255, 226, 110), 3.6, 1, 0.3)
P.append(('T6b', '41 s', 'Satu gambar, satu pemilik. (garis kapur putus-putus: gambar, pemilik, motor)', 'kamera di pos menatap keluar; garis kapur di dunia (T5)', scene((3.0, 1.6, 3.4), (3.6, 1.2, 8.0), dotted, fov=58)))
P.append(('T6c', '44 s', 'Pak Sarto tak menghafal plat. Ia menghafal cerita.', 'MS Sarto mengetuk pelipis; push-in', scene((2.2, 1.2, 4.6), (3.5, 1.2, 6.1), lambda sc: sc.person('sarto', 3.45, 6.1, 'smug', 'idle'))))
P.append(('T7', '49,9 s', 'Pak Sarto tersenyum: "Motor Ibu? Karcisnya ada di kepala saya."', 'bingkai sama dengan T1a (callback); push ke CU', scene((1.9, 0.75, 3.7), (3.5, 1.2, 6.0), lambda sc: (sc.person('sarto', 3.45, 6.0, 'proud', 'shrug'), sc.person('lastri', 1.4, 4.7, 'surprised')))))
import pickle; pickle.dump(P, open('/tmp/panels.pkl', 'wb'))
def sheet(items, title, path):
    cols = 4; pw, ph = 330, 587; gx, gy = 40, 150; rows = (len(items) + cols - 1) // cols; rh = ph + 225
    cv = Cv(cols * (pw + gx) + gx, gy + rows * rh + 40, (247, 243, 234), S=1)
    cv.text((gx, 30), title, 38, bold=True); cv.text((gx, 86), 'Konsep 2D dari kamera 3D mini (posisi dalam meter). Bukan hasil akhir; model 3D dan set dibangun di engine setelah disetujui.', 22, (90, 80, 100))
    for i, (pid, t, narr, cam, im) in enumerate(items):
        x = gx + (i % cols) * (pw + gx); y = gy + (i // cols) * rh
        cv.im.paste(im.convert('RGBA'), (x, y)); cv.d.rectangle([x, y, x + pw, y + ph], outline=INK, width=3)
        cv.d.rectangle([x, y + int(ph * 0.703) - 26, x + pw, y + int(ph * 0.703) + 26], outline=(240, 90, 90), width=1)   # caption zone (70 %)
        cv.text((x, y + ph + 8), f'{pid}  ·  {t}', 22, bold=True)
        for j, l in enumerate(textwrap.wrap(narr, 30)[:4]): cv.text((x, y + ph + 40 + j * 23), l, 18)
        for j, l in enumerate(textwrap.wrap('kamera: ' + cam, 36)[:3]): cv.text((x, y + ph + 138 + j * 21), l, 16, (90, 80, 100))
    cv.out().save(path)
sheet(P[:8], 'KARCIS DI KEPALA  ·  Storyboard 1/2  (T1 sampai T4)', '/home/claude/animated-shorts-kit/code/out/previz_3a_storyboard.png')
sheet(P[8:], 'KARCIS DI KEPALA  ·  Storyboard 2/2  (T4 sampai T7)', '/home/claude/animated-shorts-kit/code/out/previz_3b_storyboard.png'); print(len(P), 'panel')
