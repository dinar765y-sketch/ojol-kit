# BRIEF video — Karcis di Kepala (tukang parkir tanpa karcis)

Status: **draf v1. Menunggu persetujuan** naskah, pemeran, set, dan visualisasi. Belum ada kode adegan 3D yang dibangun.
Dibuat dengan urutan workflow baru: **perbandingan dengan 19 aspek + keragaman (kode) → visualisasi → persetujuan → bangun.**

## Yang berubah dari v0, dan kenapa

Masukan pengguna: karakter dan elemen lain tidak boleh sama di tiap video (membosankan) dan harus mengikuti tema dan narasi. v0 memakai pemeran dan set bawaan kit (Rudi, Ratna, koordinator, kampung), jadi dibuang.

| | v0 | v1 (sekarang) |
|---|---|---|
| pemeran | rudi, ratna, pelanggan, koordinator (kit lama) | **5 tokoh baru**: Pak Sarto, Bu Lastri, Mas Anto, Bu Yati, Mas Dimas + 2 figuran |
| set | `KampungWorld` (dipakai ulang) | **Pasar Karang Sari** pagi hari (baru) |
| waktu / palet | sore keemasan | pagi sejuk: biru terpal, hijau sayur, oranye, aksen kuning |
| keluarga kamera | B (cut rapat, 24 shot) | **A** (take panjang, 7 shot, kamera menyeberang) |
| hook | "X, tapi Y" (sama pola dengan video 02) | hitungan berirama + pertanyaan: "Satu tukang parkir, nol karcis, nol motor hilang. Kok bisa?" |
| benda utama | dinding gambar di bilik kayu | **dinding kapur** (papan tulis hijau, 8 gambar konyol) |
| caption | putih saja | putih + **kata kunci kuning** (fitur baru engine: `HILITE`) |
| aspek tema | tidak ada | **6 aspek tema (T1–T6)** di bawah |

## Hasil perbandingan otomatis (`npm run check:brief -- src/videos/03_tukang_parkir/spec.json`)

Laporan lengkap: `PERBANDINGAN.md` (dibuat otomatis dari `spec.json`).
- **Kepatuhan:** 9 aturan keras lolos (1080×1920, 53 detik, 2,26 kata/detik, hook 10 kata, mode tajam, caption di 70 %, 19 aspek terisi, penyimpangan beralasan, 6 aspek tema lengkap).
- **Angka vs 16 acuan:** durasi, panjang shot, dan gerak kamera di dalam rentang keluarga A. Satu penyimpangan dicatat dengan alasan di aspek 18 (acuan keluarga A memakai dissolve; engine belum punya).
- **Keragaman vs 02_ojol_telat, 01_example, dan 3 acuan:** set baru, 5 karakter baru (tidak ada yang dipakai ulang atau mirip topi/baju), palet berjarak ≥ 26,8 dari semua (terdekat ke acuan SPBU; ambang peringatan 18), keluarga kamera A (belum pernah dipakai), waktu pagi, benda utama dan pola hook belum pernah dipakai; caption putih+kuning hanya sama dengan satu acuan (`ref_bambu`).

## Naskah (`script.txt`) — 121 kata, perkiraan 53 s

```
[hook]     Satu tukang parkir, nol karcis, nol motor hilang. Kok bisa?
[sarto]    Namanya Pak Sarto. Tiga puluh motor sehari, tanpa selembar kertas.
[complain] Pembeli protes: "Mana karcisnya, Pak?" Jawabnya cuma: "Nggak perlu."
[boss]     Kepala pasar curiga: uangnya pasti masuk kantong sendiri.
[count]    Ia hitung setoran. Tiga puluh motor, sembilan puluh ribu. Pas.
[test]     Lalu ia menyuruh Anto pura-pura mencuri motor Bu Yati.
[stop]     Pak Sarto langsung menahannya: "Itu motor Bu Yati. Dia belum keluar."
[confused] Kepala pasar bingung. Tak ada catatan di mana pun.
[wall]     Lalu ia lihat dinding pos. Penuh gambar konyol.
[draw]     Kelapa pakai helm kuning. Ayam naik motor. Satu gambar, satu pemilik.
[explain]  Pak Sarto tak menghafal plat. Ia menghafal cerita.
[ask]      Kepala pasar pun minta karcis untuk motornya sendiri.
[end]      Pak Sarto tersenyum: "Motor Ibu? Karcisnya ada di kepala saya."
```

Struktur: klaim (hook) → tokoh (sarto) → keluhan berantai (complain) → bukti meleset (count, test, stop) → penyelidik (boss, confused) → benda penyebab (wall) → penjelasan (draw, explain) → callback (ask, end).
Setup–payoff: motor merah Bu Yati (helm kuning + kelapa) terlihat jelas di `[test]` dan `[stop]`; "kelapa pakai helm kuning" di `[draw]` adalah gambarnya.
Kata kunci kuning (`HILITE`): nol, karcis, karcisnya, hilang, gambar, cerita.

## Cek fakta dan orisinalitas (aspek 21)

- **Konteks nyata:** Dishub mengimbau jukir wajib memberi karcis sebagai bukti pembayaran (Dishub Kudus, 16 Juni 2025; jateng.bpk.go.id "CB Juni 97"); jukir tanpa karcis sering dianggap tidak resmi (mojok.co); hukumonline: kehilangan kendaraan di parkir menjadi tanggung jawab pengelola, "tidak bertanggung jawab atas kehilangan" adalah klausula baku yang tidak sah. Karena itu cerita **ditandai fiksi** dan penutupnya dibuat sebagai lelucon, bukan saran.
- **Keputusan Anda:** satu baris di deskripsi video: "Cerita fiksi. Di dunia nyata, minta karcis resmi."
- **Angka:** 30 motor × Rp3.000 = Rp90.000.
- **Short serupa:** 3 pencarian web tidak menemukan video dengan cerita yang sama (hanya artikel). Alat saya tidak menjangkau isi YouTube/TikTok/Instagram: **cari manual** ("tukang parkir tanpa karcis", "jukir hafal motor", "parking attendant no ticket memory").
- **Beda dengan acuan `parkir`:** acuan itu soal gulungan karcis bernomor urut dan orang yang membayar tanpa membawa motor; kita tanpa karcis dan memakai ingatan lewat gambar. Pemeran, set, kostum, palet, tarif, dan twist semuanya berbeda.

## Visualisasi (konsep 2D; model 3D dibangun setelah disetujui)

| gambar | isi |
|---|---|
| `previz_1_karakter.png` | 5 tokoh + 2 figuran, rentang ekspresi, uji siluet |
| `previz_2_set_denah.png` | denah Pasar Karang Sari (meter), posisi tokoh, jalur kamera tiap take, skrip warna |
| `previz_3a_storyboard.png`, `previz_3b_storyboard.png` | 17 panel dari kamera 3D mini (posisi meter yang sama dengan denah) |
| `previz_4_dinding_kapur.png` | benda utama: dinding kapur dengan 8 gambar konyol |

Sumber kode visualisasi: `previz/` (`previz_lib.py`, `previz_3d.py`, `chalk.py`, `sheet_*.py`). Garis merah di panel storyboard = zona caption (70 % tinggi layar).

## Delapan belas aspek + aspek tema

Keputusan tiap aspek (19 aspek, T1–T6) ada di `spec.json` dan tercetak lengkap di `PERBANDINGAN.md`. Ringkasan aspek tema:
- **T1 Bahasa gambar kapur** · 8 gambar satu gaya, tiap gambar terikat pada tokoh/benda yang sudah tampil sebelum reveal.
- **T2 Teka-teki yang adil** · dinding kapur kecil/separuh terlihat di ≥ 3 shot sebelum reveal; motor Bu Yati jelas di shot uji.
- **T3 Pasar yang hidup** · ≥ 4 figuran bergerak di tiap shot lebar, siluet berbeda.
- **T4 Bunyi pasar** · ambience pasar terus berjalan; peluit Anto sekali.
- **T5 Garis penghubung ingatan** · garis kapur putus-putus di dunia menghubungkan gambar, pemilik, motor.
- **T6 Etika fiksi** · ditandai fiksi di deskripsi.

## Tabel 7 take (keluarga A; waktu = perkiraan, final dari Whisper)

| take | detik | narasi | siapa di mana (m) | kamera | petunjuk (T2) / efek |
|---|---|---|---|---|---|
| T1 | 0–9,5 | hook + sarto | Sarto di depan pos (3,45; 6,0) | MS sudut rendah, push → pull-back + crane ke WS tinggi (12 motor, pos, gapura) → arc ke MS Sarto | dinding kapur gelap di pos terlihat kecil · kabut tipis, sinar rendah dari kiri |
| T2 | 9,7–17 | complain + boss | Dimas (2,1; 4,9) menunjuk, Sarto angkat bahu; kamera menyeberang ke kiri: Lastri (−1,7; 8,2) tangan bersilang | dua-shot arc → travelling kiri | dinding kapur tampak di belakang Sarto |
| T3 | 17–21,5 | count | Lastri di meja pos (5,0; 7,1) | CU dari depan meja → push ke ECU kaleng "Rp90.000" | uang logam: SFX |
| T4 | 21,6–30,3 | test + stop | Lastri berbisik ke Anto (0,3; 7,4); Anto mengendap ke motor Bu Yati (baris, ke-3); Sarto menahan (3,5; 7,7) | dua-shot → WS tinggi mengikuti Anto → MS arc Sarto + Anto | motor merah + helm kuning + kelapa jelas · tetes keringat, peluit sekali |
| T5 | 30,4–37,8 | confused + wall | Lastri bingung (0,6; 8,0) lalu ke pos | CU → push menuju pos → dolly reveal dinding kapur | berkas cahaya ke dinding · "pop" |
| T6 | 37,9–46,2 | draw + explain | ECU gambar kelapa → ayam; Yati ke motornya (2,9; 8,7); Sarto mengetuk pelipis | ECU → WS dari pos ke luar → MS push | garis kapur putus-putus kuning di dunia |
| T7 | 46,3–54,1 | ask + end | Lastri (1,4; 4,7) minta karcis; Sarto tersenyum di bingkai T1 | MS → CU push; bingkai = T1 (callback) | – |

## Yang harus dibangun setelah disetujui

1. **Kosakata karakter baru di engine** (Lite dan Full, add-only): topi caping, topi rimba, baseball terbalik, kerudung, rambut ikal; baju kaus + sarung, polo + kargo, flanel, kemeja + rok, kaus garis + jarik; 5 entri `LOOKS`/`SHAPES` + 2 figuran. Kosakata lama (6 rambut, 4 topi, 5 baju) terlalu kecil: itu salah satu sebab karakter terasa sama.
2. **Set Pasar Karang Sari** (set.tsx baru, koordinat dari denah), pos parkir, dinding kapur (tekstur ≥ 2.048 px), 12 motor, kios, gapura; `solids` untuk gates.
3. **Suara:** rekam/buat suara (saya tidak bisa membuat audio di sini) → −14 LUFS → Whisper `--language id` → `timeline.py`.
4. `HILITE` di `look.ts`, gates (hard = 0), render Full HD mode tajam di komputer Anda, `check_output.py`.

## Gerbang

- ☑ F0 ide (no. 1), fakta dicek, short serupa dicari (web)
- ☑ F1 keluarga gaya A, durasi, gaya caption
- ☑ F5b perbandingan otomatis (`check_brief.py`) lolos
- ☑ F5c visualisasi dibuat
- ☐ **persetujuan pengguna: naskah + pemeran + set + visualisasi**
- ☐ F3 suara · F4 karakter di engine · F5 set · F6 takes · F7 bangun · F8 gates · F9 render + `check_output.py` · F10 tonton semua

## Log versi

| versi | tanggal | perubahan | hasil | catatan pengguna |
|---|---|---|---|---|
| v0 | 2026-12-09 | naskah + BRIEF pertama (pemeran dan set kit lama) | – | "karakter dan lainnya jangan sama terus" |
| v1 | 2026-12-09 | pemeran, set, palet, kamera, hook baru; 6 aspek tema; perbandingan otomatis; visualisasi | `check_brief` lolos (0 pelanggaran keras) | menunggu |
