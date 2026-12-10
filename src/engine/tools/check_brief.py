#!/usr/bin/env python3
"""check_brief.py - COMPARE a new video's spec with the workflow BEFORE anything is built (v2.3).
Usage:  python3 check_brief.py <spec.json> [--md report.md] [--matrix]
 1. Compliance: the 19 aspects (+ theme-specific aspects T1..Tn) are all filled; hard rules (1080x1920, 45-65 s, words/s, hook length, sharp mode,
    caption position); numbers compared with the ranges measured on the 16 references (references/analisis_16_acuan/acuan_16.json).
 2. Variety ("do not repeat the same look every video"): the spec is compared with every earlier video and reference in library/registry.json:
    same set, reused characters, look-alike characters, palette distance (CIELAB), time of day, hero object, hook pattern, camera family, caption style.
Exit code 1 if a hard rule FAILS (a deviation needs a written reason in spec.aspects[n].reason).  --matrix prints the palette distances between the
videos already in the registry (this is how the variety thresholds were calibrated).  Thresholds are PROPOSED; edit TH below after you see real numbers."""
import sys, json, math, statistics
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
TH = dict(pal_fail=12.0, pal_warn=18.0, cast_de=18.0, cast_self_de=22.0, dur=(45, 65), wps_id=(2.0, 2.6), wps_en=(3.3, 3.8), hook_max=14, cap_y=(0.66, 0.74))

def lab(h):
    h = h.lstrip('#'); r, g, b = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047; y = 0.2126 * r + 0.7152 * g + 0.0722 * b; z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    t = lambda v: v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116
    return (116 * t(y) - 16, 500 * (t(x) - t(y)), 200 * (t(y) - t(z)))
de = lambda a, b: math.dist(lab(a), lab(b))
def pal_dist(a, b):   # how far palette a is from palette b: mean over colours of a of the nearest colour in b (CIELAB dE76)
    return statistics.mean(min(de(c, d) for d in b) for c in a)

def ranges(rows, key, fam=None):
    v = [r[key] for r in rows if r.get(key) is not None and (fam is None or r['keluarga'].startswith(fam))]
    return (min(v), statistics.median(v), max(v)) if v else None

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--') and x != (sys.argv[sys.argv.index('--md') + 1] if '--md' in sys.argv else None)]
    reg = json.load(open(ROOT / 'library' / 'registry.json'))['videos']
    if '--matrix' in sys.argv:
        print('palette distance (row -> column, CIELAB dE76; bigger = more different)')
        ids = [v['id'] for v in reg]; print(' ' * 16 + ''.join(f'{i[:11]:>12}' for i in ids))
        for v in reg: print(f"{v['id']:16}" + ''.join(f"{(pal_dist(v['palette'], w['palette']) if v is not w else 0):12.1f}" for w in reg))
        if not a: return
    if not a: print(__doc__); sys.exit(2)
    S = json.load(open(a[0])); acuan = json.load(open(ROOT / 'references' / 'analisis_16_acuan' / 'acuan_16.json'))
    rows = []   # (section, id, level, status, message)   status: OK / DEV (deviation) / FAIL / warn / info
    def add(sec, i, lvl, ok, msg, warn=False): rows.append((sec, i, lvl, 'OK' if ok else ('warn' if warn else 'FAIL'), msg))
    T, fam = S['targets'], S['family']
    # ---- 1. compliance
    add('A', 'H1', 'HARD', S['resolution'] == [1080, 1920] and S['fps'] >= 30, f"resolusi {S['resolution']} @ {S['fps']} fps (wajib 1080x1920, >= 30 fps)")
    add('A', 'H2', 'HARD', TH['dur'][0] <= T['duration_s'] <= TH['dur'][1], f"durasi target {T['duration_s']} s (45-65 s)")
    wps = T['words'] / T['duration_s']; lo, hi = TH['wps_id'] if S['language'] == 'id' else TH['wps_en']
    add('A', 'H3', 'HARD', lo <= wps <= hi, f"{T['words']} kata / {T['duration_s']} s = {wps:.2f} kata/detik (acuan {S['language']}: {lo}-{hi})")
    add('A', 'H4', 'HARD', 4 <= T['hook_words'] <= TH['hook_max'], f"hook {T['hook_words']} kata (4-{TH['hook_max']})")
    add('A', 'H5', 'HARD', T.get('sharp_mode') is True and T.get('whip') is False, f"mode tajam={T.get('sharp_mode')}, whip={T.get('whip')} (wajib: tajam, tanpa whip blur)")
    add('A', 'H6', 'HARD', TH['cap_y'][0] <= T['caption_centre_y'] <= TH['cap_y'][1], f"pusat caption {T['caption_centre_y']} (0.66-0.74)")
    missing = [str(i) for i in range(1, 20) if not S.get('aspects', {}).get(str(i), {}).get('decision')]
    add('A', 'H7', 'HARD', not missing, '19 aspek terisi' if not missing else 'aspek kosong: ' + ','.join(missing))
    nodev = [i for i, v in S.get('aspects', {}).items() if v.get('deviates') and not v.get('reason')]
    add('A', 'H8', 'HARD', not nodev, 'semua penyimpangan punya alasan' if not nodev else 'penyimpangan tanpa alasan: ' + ','.join(nodev))
    bad = [t.get('id', '?') for t in S.get('theme_aspects', []) if not (t.get('name') and t.get('rule') and t.get('check'))]
    add('A', 'H9', 'HARD', len(S.get('theme_aspects', [])) >= 3 and not bad, f"{len(S.get('theme_aspects', []))} aspek tema, masing-masing punya nama+aturan+cara cek" if not bad else 'aspek tema tak lengkap: ' + ','.join(bad))
    for key, tkey, lab_, f in [('durasi_s', 'duration_s', 'durasi', None), ('shot_rata2_s', 'avg_shot_s', f'shot rata-rata (keluarga {fam})', fam), ('kamera_bergerak_pct', 'camera_moving_pct', f'kamera bergerak % (keluarga {fam})', fam)]:
        r = ranges(acuan, key, f); v = T[tkey]
        ok = r[0] <= v <= r[2]; rows.append(('B', 'R-' + tkey, 'range', 'OK' if ok else 'DEV', f"{lab_}: target {v}; acuan min/median/maks {r[0]:.1f}/{r[1]:.1f}/{r[2]:.1f}" + ('' if ok else '  -> tulis alasan di BRIEF')))
    # ---- 2. variety
    own = [v for v in reg if v['kind'] == 'own']; last = own[-1] if own else None
    same_set = [v['id'] for v in reg if v['set'] == S['set']['id']]
    add('V', 'V1', 'HARD', not same_set, 'set baru: ' + S['set']['id'] if not same_set else f"set sama dengan {same_set}")
    reuse = [(c['id'], v['id']) for c in S['cast'] for v in reg for d in v['cast'] if d['id'] == c['id']]
    add('V', 'V2', 'HARD', not reuse, f"{len(S['cast'])} karakter, semuanya baru" if not reuse else f"karakter dipakai ulang: {reuse}")
    near = [(c['id'], d['id'], v['id']) for c in S['cast'] for v in reg for d in v['cast'] if (c['headwear'] == d['headwear'] and c['outfit'] == d['outfit']) or (c['headwear'] == d['headwear'] and de(c['main'], d['main']) < TH['cast_de'])]
    add('V', 'V3', 'warn', not near, 'tak ada karakter yang mirip (topi/baju/warna) dengan video lain' if not near else f"mirip: {near}", warn=True)
    hw = [c['headwear'] for c in S['cast']]; cl = [(c['id'], d['id'], round(de(c['main'], d['main']))) for i, c in enumerate(S['cast']) for d in S['cast'][i + 1:] if de(c['main'], d['main']) < TH['cast_self_de']]
    add('V', 'V4', 'warn', len(set(hw)) == len(hw) and not cl, 'siluet kepala/topi dan warna utama antar-tokoh berbeda semua' if len(set(hw)) == len(hw) and not cl else f"topi sama: {[h for h in set(hw) if hw.count(h) > 1]}, warna terlalu dekat: {cl}", warn=True)
    dists = {v['id']: pal_dist(S['palette'], v['palette']) for v in reg}; mn = min(dists, key=dists.get)
    own_min = min((dists[v['id']] for v in own), default=99)
    add('V', 'V5', 'HARD', min(dists.values()) >= TH['pal_fail'], 'palet: jarak terdekat ' + f"{dists[mn]:.1f} ke {mn}; " + ', '.join(f"{k} {x:.1f}" for k, x in dists.items()))
    add('V', 'V6', 'warn', min(dists.values()) >= TH['pal_warn'], f"palet cukup jauh (>= {TH['pal_warn']}) dari semua" if min(dists.values()) >= TH['pal_warn'] else f"palet agak dekat ke {mn} ({dists[mn]:.1f} < {TH['pal_warn']})", warn=True)
    for key, lbl in [('tod', 'waktu/cahaya'), ('hero_prop', 'benda utama'), ('hook_type', 'pola hook'), ('family', 'keluarga kamera')]:
        val = S['set']['tod'] if key == 'tod' else S[key] if key != 'family' else S['family']
        used = [v['id'] for v in reg if (v.get(key) == val)] if key != 'tod' else [v['id'] for v in reg if v.get('tod') == val]
        ok = not used; rows.append(('V', 'V-' + key, 'info', 'OK' if ok else 'same', f"{lbl}: '{val}' " + ('belum pernah dipakai' if ok else f"sama dengan {', '.join(used)}")))
    nz = lambda t: (t or '').replace('putih', 'white')   # registry and specs may use Indonesian or English colour words
    cc = nz(S['caption']['color']); used = [v['id'] for v in reg if nz(v.get('caption_color')) == cc]
    rows.append(('V', 'V-caption', 'info', 'OK' if not used else 'same', f"gaya caption '{cc}' " + ('belum pernah dipakai' if not used else f"sama dengan {', '.join(used)}")))
    # ---- print
    hard = [r for r in rows if r[2] == 'HARD' and r[3] == 'FAIL']
    print(f"BRIEF CHECK  {S['id']}  ({S['title']})")
    for sec, name in (('A', 'A. Kepatuhan pada workflow (19 aspek + aspek tema)'), ('B', 'B. Angka vs rentang 16 acuan'), ('V', 'C. Keragaman vs video sebelumnya dan acuan')):
        print('\n' + name)
        for s, i, lvl, st, msg in rows:
            if s == sec: print(f"  {st:5} {i:12} {msg}")
    print(f"\nRESULT: {'PASS' if not hard else 'FAIL'}  hard failures = {len(hard)}   (DEV = di luar rentang acuan, butuh alasan; warn = pertimbangkan; same = pola sama dengan video lain)")
    if '--md' in sys.argv:
        p = sys.argv[sys.argv.index('--md') + 1]; L = [f"# Perbandingan BRIEF — {S['title']} ({S['id']})", '', f"Hasil: **{'LOLOS' if not hard else 'GAGAL'}**, pelanggaran keras = {len(hard)}. Dibuat otomatis oleh `check_brief.py` dari `spec.json`.", '']
        for sec, name in (('A', 'A. Kepatuhan pada workflow'), ('B', 'B. Angka vs rentang 16 acuan'), ('V', 'C. Keragaman vs video sebelumnya dan acuan')):
            L += [f'## {name}', '', '| status | cek | keterangan |', '|---|---|---|'] + [f'| {st} | {i} | {msg} |' for s, i, lvl, st, msg in rows if s == sec] + ['']
        L += ['## Sembilan belas aspek + aspek tema', '', '| # | aspek | keputusan | menyimpang? |', '|---|---|---|---|']
        for i in range(1, 20):
            v = S['aspects'].get(str(i), {}); L.append(f"| {i} | {v.get('name', '')} | {v.get('decision', '')} | {('ya: ' + v.get('reason', '')) if v.get('deviates') else 'tidak'} |")
        for t in S.get('theme_aspects', []): L.append(f"| {t['id']} | {t['name']} | {t['rule']} (cek: {t['check']}) | aspek tema |")
        open(p, 'w').write('\n'.join(L) + '\n'); print('laporan ditulis ke', p)
    sys.exit(1 if hard else 0)

if __name__ == '__main__': main()
