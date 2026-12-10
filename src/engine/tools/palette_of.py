#!/usr/bin/env python3
"""palette_of.py - dominant colours of one or more images (v2.3). Used to fill library/registry.json and to compare palettes.
Usage:  python3 palette_of.py img1.png [img2.png ...] [--k 6]     -> JSON {"palette": ["#rrggbb", ...], "share": [..]}  (sorted by area)
Method: k-means (OpenCV) on up to 30k pixels sampled from all the images together; no opinions, just numbers."""
import sys, json
import numpy as np, cv2
def palette(paths, k=6, n=30000, seed=7):
    rng = np.random.default_rng(seed); px = []
    for p in paths:
        im = cv2.imread(p)
        if im is None: raise SystemExit(f'cannot read {p}')
        im = cv2.resize(im, (180, int(180 * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA).reshape(-1, 3)
        px.append(im[rng.choice(len(im), min(len(im), n // len(paths)), replace=False)])
    X = np.concatenate(px).astype(np.float32)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 40, 0.5)
    _, lab, cen = cv2.kmeans(X, k, None, crit, 4, cv2.KMEANS_PP_CENTERS)
    cnt = np.bincount(lab.ravel(), minlength=k); order = np.argsort(-cnt)
    hexes = ['#%02x%02x%02x' % tuple(int(v) for v in cen[i][::-1]) for i in order]
    return hexes, [round(float(cnt[i] / cnt.sum()), 3) for i in order]
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; k = int(sys.argv[sys.argv.index('--k') + 1]) if '--k' in sys.argv else 6
    if '--k' in sys.argv: a = [x for x in a if x != str(k)]
    if not a: print(__doc__); sys.exit(1)
    h, s = palette(a, k); print(json.dumps({'palette': h, 'share': s}))
