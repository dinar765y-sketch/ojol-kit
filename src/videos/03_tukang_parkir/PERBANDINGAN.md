# Perbandingan BRIEF — Karcis di Kepala (03_tukang_parkir)

Hasil: **LOLOS**, pelanggaran keras = 0. Dibuat otomatis oleh `check_brief.py` dari `spec.json`.

## A. Kepatuhan pada workflow

| status | cek | keterangan |
|---|---|---|
| OK | H1 | resolusi [1080, 1920] @ 30 fps (wajib 1080x1920, >= 30 fps) |
| OK | H2 | durasi target 53 s (45-65 s) |
| OK | H3 | 121 kata / 53 s = 2.28 kata/detik (acuan id: 2.0-2.6) |
| OK | H4 | hook 10 kata (4-14) |
| OK | H5 | mode tajam=True, whip=False (wajib: tajam, tanpa whip blur) |
| OK | H6 | pusat caption 0.7 (0.66-0.74) |
| OK | H7 | 19 aspek terisi |
| OK | H8 | semua penyimpangan punya alasan |
| OK | H9 | 6 aspek tema, masing-masing punya nama+aturan+cara cek |

## B. Angka vs rentang 16 acuan

| status | cek | keterangan |
|---|---|---|
| OK | R-duration_s | durasi: target 53; acuan min/median/maks 47.7/63.8/116.5 |
| OK | R-avg_shot_s | shot rata-rata (keluarga A): target 7.6; acuan min/median/maks 6.3/18.9/63.5 |
| OK | R-camera_moving_pct | kamera bergerak % (keluarga A): target 65; acuan min/median/maks 20.3/67.3/79.0 |

## C. Keragaman vs video sebelumnya dan acuan

| status | cek | keterangan |
|---|---|---|
| OK | V1 | set baru: pasar_pagi_karang_sari |
| OK | V2 | 5 karakter, semuanya baru |
| OK | V3 | tak ada karakter yang mirip (topi/baju/warna) dengan video lain |
| OK | V4 | siluet kepala/topi dan warna utama antar-tokoh berbeda semua |
| OK | V5 | palet: jarak terdekat 26.8 ke ref_spbu; 01_example 28.9, 02_ojol_telat 34.9, ref_spbu 26.8, ref_parkir 36.4, ref_bambu 27.2 |
| OK | V6 | palet cukup jauh (>= 18.0) dari semua |
| OK | V-tod | waktu/cahaya: 'pagi' belum pernah dipakai |
| OK | V-hero_prop | benda utama: 'dinding kapur penuh gambar' belum pernah dipakai |
| OK | V-hook_type | pola hook: 'hitungan berirama + pertanyaan' belum pernah dipakai |
| OK | V-family | keluarga kamera: 'A' belum pernah dipakai |
| same | V-caption | gaya caption 'white+kuning' sama dengan ref_bambu |

## Sembilan belas aspek + aspek tema

| # | aspek | keputusan | menyimpang? |
|---|---|---|---|
| 1 | Resolusi | 1080x1920 (9:16), 30 fps, h264 yuv420p; render akhir mode tajam; check_output.py R1-R7 harus lolos | tidak |
| 2 | Gerak kamera | gerak panjang menyeberang antar tokoh (arc dan dolly sejajar deretan motor), push-in ke benda tepat di kata bendanya, pull-back untuk reveal dinding; tanpa whip; bergerak sekitar 65 % waktu | tidak |
| 3 | Pola kamera | keluarga A: 7 shot panjang (rata-rata 7,6 s); bingkai hook diulang di akhir; berbeda dari 02 yang memakai cut rapat | tidak |
| 4 | Suara | narator pria santai 2,3 kata/detik, -14 LUFS; bed: ambience pasar pagi (murmur, timbangan, motor lewat) + ukulele ringan; SFX: kapur menggores, pop gambar, peluit Anto sekali, uang logam; semua berlisensi | tidak |
| 5 | Caption/teks | putih tebal + outline hitam, 1-3 kata, pusat 70 %; kata kunci kuning (HILITE: nol, karcis, hilang, gambar, cerita); teks di dunia: gapura PASAR KARANG SARI, label kaleng SETORAN + Rp90.000; dinding kapur tanpa tulisan | tidak |
| 6 | Warna | pagi sejuk: langit biru muda ke krem, bayangan biru lembut; terpal biru #2F73C9 dan oranye #F28B2C, hijau sayur #58A64A; aksen kuning #FFD43B (kelapa, helm); papan kapur hijau tua #23403A | tidak |
| 7 | Karakter | 5 tokoh baru (sarto, lastri, anto, yati, dimas) + 2 figuran; tidak ada yang dipakai ulang dari video lain | tidak |
| 8 | Kostum | tiap tokoh punya satu siluet kepala: caping, kerudung, topi rimba, rambut ikal, baseball terbalik; satu keluarga warna per tokoh (bata/hijau tua, plum/gading, marun/khaki, hijau muda/cokelat jarik, teal/oranye) | tidak |
| 9 | Aksi karakter | Sarto: telapak terbuka (shrug), mengetuk pelipis; Lastri: cross lalu menghitung uang; Anto: berjalan pelan miring (aksi sneak opsional); Yati: membawa kelapa; Dimas: menunjuk marah | tidak |
| 10 | Latar tempat | satu lokasi baru: pelataran Pasar Karang Sari pagi hari (gapura, 4 kios terpal, pos parkir bambu + seng, 12 motor, paving, pohon, kabut tipis) | tidak |
| 11 | Efek | kabut tipis + berkas cahaya rendah dari kiri; pop saat gambar kapur muncul; garis putus-putus kapur penghubung; tetes keringat Anto; tanpa DOF dan tanpa whip blur | tidak |
| 12 | Ekspresi wajah | Sarto smug/neutral/proud; Dimas angry; Lastri smirk, surprised, worried, shock, happy; Anto smirk lalu worried; Yati happy | tidak |
| 13 | Penambahan karakter | ya: 5 karakter + 2 figuran; perlu kosakata baru di engine (topi caping, topi rimba, baseball terbalik, kerudung, rambut ikal, baju kaus+sarung, polo+kargo, flanel, kemeja+rok, kaus garis+jarik) | tidak |
| 14 | Adegan per shot | tabel 7 shot di BRIEF.md dengan kolom petunjuk (fair-play) | tidak |
| 15 | Properti | benda utama: dinding kapur (8 gambar); pendukung: kaleng setoran + uang, kalkulator, papan jepit, keranjang kelapa muda, helm kuning, timbangan, kardus, terpal, 12 motor berwarna beda | tidak |
| 16 | Komposisi | deretan motor menuntun mata ke pos (diagonal); wajah di atas 60 % tinggi layar; bagian 62-78 % kosong untuk caption; benda utama besar saat ECU | tidak |
| 17 | Visual HD tanpa blur | mode tajam: props_sharp.json (tanpa DOF, tanpa grain), PNG, CRF 16; tekstur HD (TEX_SCALE 2) | tidak |
| 18 | Ritme cut | 7 shot, 6 cut keras; bingkai hook berubah minimal 2 kali dalam 5 detik pertama lewat gerak kamera; insert dinding 3-4 s | ya: acuan keluarga A memakai dissolve; engine belum punya dissolve, diganti gerak kamera menyeberang + cut keras |
| 19 | Grafik HD tanpa blur | dinding kapur tekstur >= 2.048 x 1.280 px (skala khusus 3); gapura dan label kaleng di kanvas HD; caption berupa teks | tidak |
| T1 | Bahasa gambar kapur | 8 gambar konyol satu gaya (kapur putih/kuning/merah muda/biru muda di papan hijau tua, tebal garis sama); tiap gambar terikat pada satu tokoh atau benda yang sudah tampil sebelum reveal (cek: tabel gambar-pemilik di BRIEF; minimal 3 gambar punya padanan di shot sebelum shot 5) | aspek tema |
| T2 | Teka-teki yang adil | dinding kapur terlihat (kecil/separuh) di minimal 3 shot sebelum reveal; motor Yati (helm kuning + kelapa) jelas di shot uji pencurian (cek: kolom petunjuk di tabel shot) | aspek tema |
| T3 | Pasar yang hidup | minimal 4 figuran bergerak di tiap shot lebar, siluet berbeda semua, tidak menutupi tokoh utama (cek: daftar figuran per shot; gates FGBLOCK dan OCCL) | aspek tema |
| T4 | Bunyi pasar | ambience pasar terus berjalan di bawah suara; peluit Anto hanya sekali; tidak ada musik yang menutupi suara (cek: daftar SFX di BRIEF; -14 LUFS) | aspek tema |
| T5 | Garis penghubung ingatan | saat penjelasan, garis putus-putus kapur di dunia menghubungkan gambar, pemilik, dan motor (bukan overlay layar) (cek: ada di shot 6; terlihat di still) | aspek tema |
| T6 | Etika fiksi | ditandai fiksi di deskripsi; tidak mengajarkan bahwa parkir tanpa karcis itu benar di dunia nyata (cek: baris deskripsi ada sebelum unggah) | aspek tema |
