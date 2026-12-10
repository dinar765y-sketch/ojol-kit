import sys; sys.path.insert(0, '.')
from previz_lib import *
from PIL import Image
W, Hh = 2600, 2080
cv = Cv(W, Hh, (247, 243, 234), S=2)
cv.text((60, 40), 'KARCIS DI KEPALA  ·  Lembar karakter', 54, bold=True)
cv.text((60, 108), 'Konsep 2D dalam bahasa visual kit (kepala bola putih, anggota gerak lidi, kontur tinta). Model 3D dibangun di engine setelah disetujui. Semua tokoh baru, tidak ada yang dipakai ulang dari video lain.', 25, (90, 80, 100))
CAST = [
 ('sarto', 'Pak Sarto', 'tukang parkir · tokoh utama', ['caping jerami · kaus bata', 'sarung kotak hijau tua · handuk bahu'], ['#B5472F', '#2F5D3A', '#E8C26A'], 500, 'shrug', 'smug'),
 ('lastri', 'Bu Lastri', 'kepala pasar · penyelidik', ['kerudung plum · kacamata bulat', 'kartu pengenal · papan jepit'], ['#6A3B7A', '#F2ECDD', '#4A3060', '#2A9D8F'], 470, 'x', 'smirk'),
 ('anto', 'Mas Anto', 'satpam pasar · maling pura-pura', ['topi rimba krem · polo marun', 'celana kargo khaki · peluit'], ['#8E2C3E', '#C9B27C', '#E9DFC4', '#F2C230'], 450, 'idle', 'smirk'),
 ('yati', 'Bu Yati', 'penjual kelapa muda · pemilik motor', ['rambut ikal · kaus garis hijau', 'jarik batik · tas pinggang'], ['#7FB77E', '#F3E7CF', '#A8742B', '#8FBE5C'], 430, 'idle', 'happy'),
 ('dimas', 'Mas Dimas', 'pembeli yang protes', ['topi baseball terbalik · flanel teal', 'jeans · tas selempang'], ['#2E8B7A', '#F28B2C', '#3F5F8F', '#1E423C'], 520, 'point', 'angry')]
gy = 800
for i, (k, nm, role, lines, chips, H, pose, ex) in enumerate(CAST):
    x = 250 + i * 440
    (CHARS[k](cv, x, gy, H, ex, pose) if k in ('sarto', 'anto', 'dimas', 'yati') else CHARS[k](cv, x, gy, H, ex))
    cv.text((x, gy + 36), nm, 38, bold=True, anchor='ma'); cv.text((x, gy + 84), role, 22, (90, 80, 100), anchor='ma')
    for j, l in enumerate(lines): cv.text((x, gy + 118 + j * 28), l, 21, anchor='ma')
    for j, c in enumerate(chips): cv.ell(x - (len(chips) - 1) * 24 + j * 48, gy + 196, 16, 16, rgb(c), INK, 1.5)
for k, nm, x, H in (('kuli', 'Figuran|kuli panggul', 2290, 360), ('ibu', 'Figuran|ibu belanja', 2490, 330)):
    CHARS[k](cv, x, gy, H, 'neutral'); [cv.text((x, gy + 36 + j * 24), ln, 20, bold=(j == 0), anchor='ma') for j, ln in enumerate(nm.split('|'))]
cv.text((60, 1030), 'Rentang ekspresi (tiap tokoh berganti ekspresi di tiap beat)', 30, bold=True)
BUS = [('sarto', 'neutral', 'Sarto'), ('sarto', 'smug', 'Sarto'), ('sarto', 'proud', 'Sarto'), ('lastri', 'smirk', 'Lastri'), ('lastri', 'surprised', 'Lastri'), ('lastri', 'worried', 'Lastri'), ('lastri', 'shock', 'Lastri'),
       ('lastri', 'happy', 'Lastri'), ('anto', 'smirk', 'Anto'), ('anto', 'worried', 'Anto'), ('yati', 'happy', 'Yati'), ('dimas', 'angry', 'Dimas')]
for i, (k, ex, nm) in enumerate(BUS):
    x = 230 + (i % 6) * 420; y = 1260 + (i // 6) * 290
    HEADS[k](cv, x, y, 4.0, ex); cv.text((x + 118, y - 14), nm, 24, bold=True); cv.text((x + 118, y + 18), ex, 22, (90, 80, 100))
cv.text((60, 1700), 'Uji siluet (hitam saja): setiap tokoh tetap bisa dikenali dari bentuk kepala dan topi', 30, bold=True)
for i, k in enumerate(['sarto', 'lastri', 'anto', 'yati', 'dimas', 'kuli', 'ibu']):
    t_ = Cv(300, 340, (255, 0, 255), S=2); (CHARS[k](t_, 150, 330, 215, 'neutral', 'idle') if k in ('sarto', 'anto', 'dimas', 'yati') else CHARS[k](t_, 150, 330, 215, 'neutral'))
    rgbim = t_.out(); m = rgbim.point(lambda v: 255 if v < 250 else 0, 'L') if False else Image.eval(rgbim.convert('RGB'), lambda v: v).split()
    G = rgbim.split()[1]; mk = G.point(lambda v: 255 if v > 40 else 0)   # magenta has G = 0 : anything with G > 40 is the drawing
    blk = Image.new('RGBA', mk.size, (36, 23, 38, 255)); blk.putalpha(mk)
    cv.im.alpha_composite(blk.resize((600, 680), Image.LANCZOS), (int((120 + i * 355) * 2), int(1750 * 2)))
out = cv.out(); out.save('/home/claude/animated-shorts-kit/code/out/previz_1_karakter.png'); print(out.size)
