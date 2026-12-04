#!/usr/bin/env python3
"""Measure motion in a reference video by following a flat colour (an icon, a shape, a text colour).
usage: track_color.py VIDEO --color "#fccd56" [--tol 40] [--from F] [--to F] [--fps 30] [--fit x|y|scale]
Per frame prints centroid x, y and the blob's width (scale proxy). With --fit it normalises the chosen channel over
[from, to] and fits a CSS cubic-bezier (x1,y1,x2,y2) to it: paste into style/style.js as K.bez(...).
Also prints the fastest frame (for camera moves: compare it with what appears on screen then)."""
import argparse, subprocess, sys, math
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--color", required=True)
ap.add_argument("--tol", type=float, default=40); ap.add_argument("--from", dest="f0", type=int, default=0)
ap.add_argument("--to", dest="f1", type=int, default=None); ap.add_argument("--fps", default="30")
ap.add_argument("--fit", choices=["x", "y", "scale"]); ap.add_argument("--width", type=int, default=640)
a = ap.parse_args()
c = np.array([int(a.color[i:i + 2], 16) for i in (1, 3, 5)], float)
probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", a.video], capture_output=True, text=True).stdout.strip().split(",")
W0, H0 = int(probe[0]), int(probe[1]); W = a.width; H = int(round(H0 * W / W0 / 2) * 2)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps={a.fps},scale={W}:{H}", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(float)
f1 = a.f1 if a.f1 is not None else len(fr) - 1
k = W0 / W; rows = []
for i in range(a.f0, f1 + 1):
    m = np.linalg.norm(fr[i] - c, axis=2) < a.tol
    if m.sum() < 5: rows.append((i, None, None, None)); print(i, "-"); continue
    ys, xs = np.nonzero(m); rows.append((i, xs.mean() * k, ys.mean() * k, (xs.max() - xs.min()) * k))
    print(f"{i}\tx {rows[-1][1]:.1f}\ty {rows[-1][2]:.1f}\tw {rows[-1][3]:.1f}")
if a.fit:
    j = {"x": 1, "y": 2, "scale": 3}[a.fit]; v = [(r[0], r[j]) for r in rows if r[j] is not None]
    t = np.array([q[0] for q in v], float); y = np.array([q[1] for q in v], float)
    t = (t - t[0]) / (t[-1] - t[0]); y = (y - y[0]) / (y[-1] - y[0]) if y[-1] != y[0] else y * 0
    sp = np.convolve(np.diff(y), np.ones(3) / 3, mode='same');  # 3-frame smoothing
    print("fastest frame:", int(v[int(np.argmax(np.abs(sp)))][0]), " distance:", v[-1][1] - v[0][1])
    M = np.linspace(0, 1, 400)
    def bez(x1, y1, x2, y2, x):          # sample the parametric curve, then read y at each x
        bx = 3 * (1 - M) ** 2 * M * x1 + 3 * (1 - M) * M ** 2 * x2 + M ** 3
        by = 3 * (1 - M) ** 2 * M * y1 + 3 * (1 - M) * M ** 2 * y2 + M ** 3
        return np.interp(x, bx, by)
    best = (1e9, None); g = np.linspace(0, 1, 21)
    for x1 in g:
        for y1 in np.linspace(0, 1.2, 25):
            for x2 in g:
                for y2 in np.linspace(-0.2, 1, 25):
                    e = ((bez(x1, y1, x2, y2, t) - y) ** 2).mean()
                    if e < best[0]: best = (e, (x1, y1, x2, y2))
    x1, y1, x2, y2 = best[1]
    print(f"fit: K.bez({x1:.3f}, {y1:.3f}, {x2:.3f}, {y2:.3f})   rms {math.sqrt(best[0]):.4f}   over {len(v)} frames")
