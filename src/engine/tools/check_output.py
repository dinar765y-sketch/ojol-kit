#!/usr/bin/env python3
"""check_output.py - QA gate for OUR OWN finished render (v2.2). Run it on every render before you call it done.
Usage:  python3 check_output.py out/video_full.mp4 [--min 45] [--max 65] [--lufs -14] [--waive R6=<reason> ...]
Exit code 1 if any hard gate FAILS. Warnings never block.
Hard gates:  R1 exactly 1080x1920 (9:16) | R2 30 fps or more | R3 h264 + yuv420p | R4 duration in range | R5 audio present, -14 LUFS +-1.5
             R6 no upscaled / soft picture (hf_ratio) | R7 caption centre at 66-74 % of the height
Warnings:    W1 soft seconds (sharpness drop) | W2 caption on screen < 80 % of frames | W3 bitrate < 4000 kbps | W4 colour out of the reference range
             W5 tail: silence after the last word > 0.6 s | W6 black frame
Thresholds R6 / W1 / W3 are PROPOSED. R6 (0.12) sits between upscaled video (0.04-0.07) and native 1080x1920 engine stills (0.28-0.31); grain raises the number, so judge it in sharp mode.
Re-calibrate on your first full MP4 render, then edit THRESH below.
A waiver needs a written reason that the human accepted."""
import sys, os, re, json, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import measure_reference as M

THRESH = dict(hf_min=0.12, soft_ratio=0.35, soft_max_pct=10.0, bitrate_min=4000, lufs_tol=1.5, cap_lo=0.66, cap_hi=0.74, cap_frames_min=80.0, tail_max=0.6)

def arg(name, default, cast=float):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if not a: print(__doc__); sys.exit(2)
    v = a[0]; lo, hi, target = arg('--min', 45), arg('--max', 65), arg('--lufs', -14.0)
    waive = {}
    for i, x in enumerate(sys.argv):
        if x == '--waive' and '=' in sys.argv[i + 1]: k, r = sys.argv[i + 1].split('=', 1); waive[k] = r
    info = M.probe(v)
    pix = M.sh(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=pix_fmt', '-of', 'csv=p=0', v]).stdout.strip()
    rows = []   # (id, level, ok, message)
    def hard(i, ok, msg): rows.append((i, 'HARD', ok, msg))
    def warn(i, ok, msg): rows.append((i, 'warn', ok, msg))
    hard('R1', (info['width'], info['height']) == (1080, 1920), f"{info['width']}x{info['height']} (need 1080x1920, 9:16)")
    hard('R2', info['fps'] >= 30, f"{info['fps']} fps")
    hard('R3', info['codec'] == 'h264' and pix == 'yuv420p', f"{info['codec']} / {pix}")
    hard('R4', lo <= info['duration'] <= hi, f"{info['duration']:.1f} s (range {lo}-{hi})")
    tail = None
    if info['has_audio']:
        l, lra = M.loudness(v); p = M.pauses(v, info['duration'])
        hard('R5', l is not None and abs(l - target) <= THRESH['lufs_tol'], f"{l} LUFS (target {target} +-{THRESH['lufs_tol']}), LRA {lra}")
        if p['trailing_silence_from_s'] is not None: tail = info['duration'] - p['trailing_silence_from_s']
    else: hard('R5', False, 'no audio track')
    hf = float(np.median(M.hf_ratio(v, info['width'], info['height'])))
    hard('R6', hf >= THRESH['hf_min'], f"hf_ratio {hf:.3f} (need >= {THRESH['hf_min']}; an upscaled or blurred picture is ~0.04-0.07)")
    vis = M.visual(v, info['width'], info['height'], info['duration']); cap = vis['caption']; col = vis['colour']
    hard('R7', cap['centre_y'] is not None and THRESH['cap_lo'] <= cap['centre_y'] <= THRESH['cap_hi'], f"caption centre y = {cap['centre_y']} (need {THRESH['cap_lo']}-{THRESH['cap_hi']})")
    sv = np.array(M.sharpness(v, info['width'], info['height'])); med = float(np.median(sv)); soft = float((sv < THRESH['soft_ratio'] * med).mean() * 100)
    warn('W1', soft <= THRESH['soft_max_pct'], f"{soft:.0f} % of sampled seconds are soft (< {int(THRESH['soft_ratio']*100)} % of the median sharpness {med:.0f}); intentional whips may explain a few")
    warn('W2', (cap['frames_with_caption_pct'] or 0) >= THRESH['cap_frames_min'], f"caption on {cap['frames_with_caption_pct']} % of frames")
    warn('W3', info['bitrate_kbps'] >= THRESH['bitrate_min'], f"{info['bitrate_kbps']} kbps (low bitrate smears detail; render with --crf=16)")
    warn('W4', 0.40 <= col['brightness_V'] <= 0.68 and col['dark_p5'] >= 20 and 0.30 <= col['saturation_S'] <= 0.65, f"V {col['brightness_V']} S {col['saturation_S']} dark p5 {col['dark_p5']}")
    warn('W5', tail is None or tail <= THRESH['tail_max'], f"silence at the end: {0 if tail is None else tail:.2f} s (end 0.1-0.5 s after the last word)")
    bd = M.sh(['ffmpeg', '-nostdin', '-hide_banner', '-i', v, '-vf', 'blackdetect=d=0.3:pix_th=0.05', '-an', '-f', 'null', '-']).stderr
    blk = [float(x) for x in re.findall(r'black_start:([\d.]+)', bd) if float(x) < info['duration'] - 0.5]
    warn('W6', not blk, 'black frames at ' + ', '.join(f'{b:.1f}s' for b in blk) if blk else 'no black frames')
    fails = 0
    for i, lvl, ok, msg in rows:
        w = i in waive
        tag = 'PASS ' if ok else ('WAIVED' if (w and lvl == 'HARD') else ('FAIL ' if lvl == 'HARD' else 'warn '))
        if lvl == 'HARD' and not ok and not w: fails += 1
        print(f"{tag:6} {i:3} {msg}" + (f"   [waiver: {waive[i]}]" if w and not ok else ''))
    print(f"\nOUTPUT CHECK: {'PASS' if fails == 0 else 'FAIL'}  hard failures = {fails}")
    sys.exit(0 if fails == 0 else 1)

if __name__ == '__main__': main()
