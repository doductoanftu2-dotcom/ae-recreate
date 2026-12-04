#!/usr/bin/env python3
"""Measure things on frames by colour, so positions and timings come from pixels, not from guesses.

  measure.py bbox    <proj> <a> <b> --mask white --region x0,y0,x1,y1 [--src frames] [--tol 1]
      bounding box of the masked pixels in the region, printed only on frames where it changes
  measure.py changes <proj> <a> <b> --mask white --region x0,y0,x1,y1 [--ratio 0.45]
      frames where the masked shape is replaced (caption swaps): XOR of consecutive masks / union
  measure.py edge    <proj> <a> <b> --cols 2,14 [--mask white] [--src frames]
      lowest row where the given columns match the mask (bottom edge of a panel that wipes down)
  measure.py compare <proj> <a> <b> --mask white --region x0,y0,x1,y1 [--rebuilt check/motion] [--tol 3]
      same bbox on original and rebuilt frames; lists frames that differ by more than tol px

Masks: white (min>205), black (max<38), yellow, or rgb thresholds "r>200,g>185,b<120".
src 'frames' reads frames/fNNNN.jpg; any other folder reads <folder>/ae_fNNNN.png."""
import argparse, pathlib
import numpy as np
from PIL import Image

PRESET = {"white": "min>205", "black": "max<38", "yellow": "r>200,g>185,b<120"}

def load(proj, src, f):
    p = pathlib.Path(proj) / src / (f"f{f:04d}.jpg" if src == "frames" else f"ae_f{f:04d}.png")
    return np.asarray(Image.open(p).convert("RGB")).astype(int)

def mask(im, spec):
    spec = PRESET.get(spec, spec); m = np.ones(im.shape[:2], bool)
    ch = {"r": im[..., 0], "g": im[..., 1], "b": im[..., 2], "min": im.min(2), "max": im.max(2)}
    for part in spec.split(","):
        op = ">" if ">" in part else "<"; k, v = part.split(op)
        m &= (ch[k.strip()] > int(v)) if op == ">" else (ch[k.strip()] < int(v))
    return m

def bbox(m, region, minpx=15):
    x0, y0, x1, y1 = region; yy, xx = np.where(m[y0:y1, x0:x1])
    if len(yy) < minpx: return None
    return (int(xx.min() + x0), int(yy.min() + y0), int(xx.max() + x0), int(yy.max() + y0))

def differs(a, b, tol):
    return (a is None) != (b is None) or (a is not None and max(abs(x - y) for x, y in zip(a, b)) > tol)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["bbox", "changes", "edge", "compare"]); ap.add_argument("proj")
    ap.add_argument("a", type=int); ap.add_argument("b", type=int)
    ap.add_argument("--mask", default="white"); ap.add_argument("--region"); ap.add_argument("--cols", default="2,14")
    ap.add_argument("--src", default="frames"); ap.add_argument("--rebuilt", default="check")
    ap.add_argument("--tol", type=int); ap.add_argument("--ratio", type=float, default=0.45); ap.add_argument("--minpx", type=int, default=15)
    a = ap.parse_args()
    reg = tuple(int(x) for x in a.region.split(",")) if a.region else None
    fr = range(a.a, a.b + 1)
    if a.cmd == "bbox":
        prev = "start"; tol = 1 if a.tol is None else a.tol
        for f in fr:
            im = load(a.proj, a.src, f); v = bbox(mask(im, a.mask), reg or (0, 0, im.shape[1], im.shape[0]), a.minpx)
            if prev == "start" or differs(v, prev, tol):
                c = "" if v is None else f"  centre ({(v[0]+v[2])/2:g}, {(v[1]+v[3])/2:g})  size {v[2]-v[0]+1}x{v[3]-v[1]+1}"
                print(f, v, c); prev = v
    elif a.cmd == "changes":
        prev = None
        for f in fr:
            im = load(a.proj, a.src, f); x0, y0, x1, y1 = reg; m = mask(im, a.mask)[y0:y1, x0:x1]
            if prev is not None:
                u = (m | prev).sum(); x = (m ^ prev).sum()
                if u > 60 and x / u > a.ratio: print(f, "changed" if m.sum() > 30 else "gone", round(x / u, 2))
            prev = m
    elif a.cmd == "edge":
        c0, c1 = (int(x) for x in a.cols.split(",")); prev = "start"
        for f in fr:
            im = load(a.proj, a.src, f); col = mask(im, a.mask)[:, c0:c1].mean(1) > 0.9; ys = np.where(col)[0]
            v = int(ys.max()) if len(ys) else None
            if v != prev: print(f, v); prev = v
    else:
        tol = 3 if a.tol is None else a.tol; bad = 0
        for f in fr:
            o = load(a.proj, "frames", f); r = load(a.proj, a.rebuilt, f); rg = reg or (0, 0, o.shape[1], o.shape[0])
            bo, br = bbox(mask(o, a.mask), rg, a.minpx), bbox(mask(r, a.mask), rg, a.minpx)
            if differs(bo, br, tol): bad += 1; print(f, "original", bo, "rebuilt", br)
        print(f"{bad}/{len(fr)} frames differ by more than {tol} px")

if __name__ == "__main__":
    main()
