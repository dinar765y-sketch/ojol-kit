#!/usr/bin/env python3
"""measure_reference.py - MEASURE a reference short (v2.2). One command, one JSON, no OCR needed.
Usage:  python3 measure_reference.py <video.mp4> [out.json]
Needs:  ffmpeg + ffprobe on PATH, python3 with numpy + opencv-python (pip install numpy opencv-python).
Measures: resolution, bitrate, hard cuts (UPPER bound: fast camera moves count too; dissolves are NOT counted), shot lengths,
          camera motion (moving / drifting / fast share, push-in vs pull-back share), brightness / saturation / dark+light percentiles,
          caption band (centre y, height, share of frames with a caption, yellow share, caption changes per second = words/s PROXY),
          loudness (LUFS / LRA), pauses, sharpness (Laplacian variance at 480 px wide).
Honest limits: world motion (a train, a car) inflates camera speed; caption changes/s overestimates words/s by roughly 20-50 %;
               sharpness depends on the picture, so compare ranges, never one number. See references/12_ANALISIS_16_ACUAN.md.
"""
import sys, os, json, math, re, subprocess, statistics
import numpy as np, cv2

def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)

def probe(v):
    j = json.loads(sh(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_format', '-show_streams', v]).stdout)
    s = next(x for x in j['streams'] if x['codec_type'] == 'video')
    num, den = (s.get('r_frame_rate', '30/1').split('/') + ['1'])[:2]
    return dict(width=s['width'], height=s['height'], fps=round(float(num) / float(den), 2), codec=s.get('codec_name'),
                duration=float(j['format']['duration']), has_audio=any(x['codec_type'] == 'audio' for x in j['streams']),
                bitrate_kbps=round(os.path.getsize(v) * 8 / float(j['format']['duration']) / 1000))

def cuts(v, thr=0.3):
    r = sh(['ffmpeg', '-hide_banner', '-i', v, '-vf', f"select='gt(scene,{thr})',showinfo", '-f', 'null', '-'])
    return [float(x) for x in re.findall(r'pts_time:([0-9.]+)', r.stderr)]

def loudness(v):
    r = sh(['ffmpeg', '-hide_banner', '-i', v, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    tail = r[r.rfind('Summary'):] if 'Summary' in r else ''
    m = re.search(r'I:\s+(-?[\d.]+) LUFS', tail); lra = re.findall(r'LRA:\s+([\d.]+) LU', tail)
    return (float(m.group(1)) if m else None, float(lra[-1]) if lra else None)

def pauses(v, dur):
    r = sh(['ffmpeg', '-hide_banner', '-i', v, '-af', 'silencedetect=noise=-35dB:d=0.2', '-f', 'null', '-']).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    en = [(float(a), float(b)) for a, b in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)', r)]
    d = [b for _, b in en]
    trailing = st[-1] if st and (len(st) > len(en)) else None
    return dict(pauses=len(en), longest_s=round(max(d), 2) if d else 0.0, pause_pct=round(100 * sum(d) / dur, 1), trailing_silence_from_s=trailing)

def sharpness(v, w0, h0, every=2.5):
    w = 480; h = int(round(h0 * w / w0 / 2) * 2)
    p = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', v, '-vf', f'fps=1/{every},scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8); k = len(a) // (w * h)
    vals = [float(cv2.Laplacian(a[i * w * h:(i + 1) * w * h].reshape(h, w), cv2.CV_64F).var()) for i in range(k)]
    return vals

def hf_ratio(v, w0, h0, n=12):
    """upscale detector: spectral energy in 0.70-1.0 Nyquist vs 0.35-0.70 (native detail keeps energy there; an upscaled picture has almost none)"""
    p = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', v, '-vf', f'fps={n}/' + str(max(1, int(float(sh(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",v]).stdout or 10)))) + ',format=gray', '-f', 'rawvideo', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8); k = len(a) // (w0 * h0); out = []
    yy, xx = np.mgrid[0:h0, 0:w0]; r = np.sqrt(((yy - h0 / 2) / (h0 / 2)) ** 2 + ((xx - w0 / 2) / (w0 / 2)) ** 2)
    mid = (r >= 0.35) & (r < 0.70); hi = (r >= 0.70) & (r <= 1.0)
    for i in range(min(k, n)):
        f = a[i * w0 * h0:(i + 1) * w0 * h0].reshape(h0, w0).astype(np.float32)
        F = np.abs(np.fft.fftshift(np.fft.fft2(f * np.outer(np.hanning(h0), np.hanning(w0))))) ** 2
        out.append(float(F[hi].sum() / max(1e-9, F[mid].sum())))
    return out

def visual(v, w0, h0, dur):
    W = 360; H = int(round(h0 * W / w0 / 2) * 2)
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', v, '-vf', f'fps=10,scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    prev = None; spd = []; zd = []; Vm = []; Sm = []; P5 = []; P95 = []; n = 0
    y0, y1 = int(H * 0.45), int(H * 0.90); k5 = np.ones((5, 5), np.uint8)
    cap_cy = []; cap_h = []; cap_fr = 0; yel = 0; txt_all = 0; events = 0; pm = None
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3); n += 1
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)
        Vm.append(hsv[..., 2].mean() / 255); Sm.append(hsv[..., 1].mean() / 255); P5.append(np.percentile(g, 5)); P95.append(np.percentile(g, 95))
        band = f[y0:y1]; white = band.min(axis=2) > 225; dark = band.max(axis=2) < 60
        yl = (band[..., 2] > 200) & (band[..., 1] > 170) & (band[..., 0] < 120)
        txt = ((white | yl) & (cv2.dilate(dark.astype(np.uint8), k5) > 0)).astype(np.uint8)
        txt = cv2.morphologyEx(txt, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); area = int(txt.sum()); cur = None
        if 40 < area < 0.06 * band.shape[0] * W:
            rp = txt.sum(axis=1); top = int(np.argmax(rp)); rows = set(np.nonzero(rp > 0.25 * rp[top])[0].tolist()); lo = hi = top
            while lo - 1 in rows: lo -= 1
            while hi + 1 in rows: hi += 1
            lo2, hi2 = max(0, lo - 3), min(len(rp) - 1, hi + 3)
            cap_cy.append((y0 + (lo2 + hi2) / 2) / H); cap_h.append((hi2 - lo2 + 1) / H); cap_fr += 1
            yel += int((yl.astype(np.uint8) & txt).sum()); txt_all += area; cur = txt[lo2:hi2 + 1].copy()
        if cur is not None:
            if pm is None: events += 1
            else:
                hh = min(cur.shape[0], pm.shape[0]); inter = (cur[:hh] & pm[:hh]).sum(); uni = (cur[:hh] | pm[:hh]).sum()
                if uni and inter / uni < 0.35: events += 1
        pm = cur
        if prev is not None:
            if np.abs(g.astype(np.int16) - prev.astype(np.int16)).mean() < 18:
                pts = cv2.goodFeaturesToTrack(prev, 120, 0.01, 8)
                if pts is not None and len(pts) > 12:
                    q, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None); ok = st.ravel() == 1
                    if ok.sum() > 12:
                        M, _ = cv2.estimateAffinePartial2D(pts[ok], q[ok], method=cv2.RANSAC, ransacReprojThreshold=2.0)
                        if M is not None:
                            s = math.hypot(M[0, 0], M[1, 0])
                            spd.append(10 * (math.hypot(M[0, 2], M[1, 2]) / W * 100 + abs(s - 1) * 0.5 * H / W * 100)); zd.append((s - 1) * 10 * 100 * 0.5 * H / W)
        prev = g
    sp = np.array(spd); z = np.array(zd)
    sm = np.array([np.median(sp[max(0, i - 2):i + 3]) for i in range(len(sp))]) if len(sp) else sp
    mv = sm > 10
    pct = lambda a: round(100 * float(np.mean(a)), 1) if len(a) else None
    return dict(camera=dict(moving_pct=pct(mv), drift_pct=pct(sm > 2), fast_pct=pct(sm > 60), push_in_pct_of_moving=round(100 * float(((z > 0) & mv).sum()) / max(1, mv.sum()), 1) if len(sm) else None,
                            pull_back_pct_of_moving=round(100 * float(((z < 0) & mv).sum()) / max(1, mv.sum()), 1) if len(sm) else None, median_speed_pct_per_s=round(float(np.median(sm)), 1) if len(sm) else None),
                colour=dict(brightness_V=round(float(np.mean(Vm)), 3), saturation_S=round(float(np.mean(Sm)), 3), dark_p5=round(float(np.mean(P5)), 1), light_p95=round(float(np.mean(P95)), 1)),
                caption=dict(frames_with_caption_pct=round(100 * cap_fr / max(1, n), 1), centre_y=round(float(np.median(cap_cy)), 3) if cap_cy else None, height_frac=round(float(np.median(cap_h)), 3) if cap_h else None,
                             yellow_pct=round(100 * yel / max(1, txt_all), 1), changes_per_s_proxy=round(events / dur, 2)))

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    v = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else None
    info = probe(v); c = cuts(v); edges = [0.0] + c + [info['duration']]; d = [b - a for a, b in zip(edges, edges[1:])]
    rep = dict(file=os.path.basename(v), **info, hard_cuts_upper_bound=len(c),
               shots=dict(count=len(d), mean_s=round(statistics.mean(d), 2), median_s=round(statistics.median(d), 2), min_s=round(min(d), 2), max_s=round(max(d), 2),
                          under_1s=sum(x < 1 for x in d), s1_2=sum(1 <= x < 2 for x in d), s2_4=sum(2 <= x < 4 for x in d), s4_plus=sum(x >= 4 for x in d)))
    rep.update(visual(v, info['width'], info['height'], info['duration']))
    if info['has_audio']:
        l, lra = loudness(v); rep['audio'] = dict(lufs=l, lra=lra, **pauses(v, info['duration']))
    sv = sharpness(v, info['width'], info['height']); rep['sharpness_lap_var_480w'] = dict(median=round(float(np.median(sv)), 1), min=round(min(sv), 1), samples=len(sv))
    hf = hf_ratio(v, info['width'], info['height']); rep['hf_ratio_median'] = round(float(np.median(hf)), 4)
    s = json.dumps(rep, indent=1); print(s)
    if out: open(out, 'w').write(s)

if __name__ == '__main__': main()
