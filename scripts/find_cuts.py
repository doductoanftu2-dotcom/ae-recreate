#!/usr/bin/env python3
"""Find cut points (first frame of each new shot) by comparing small copies of consecutive frames.
Usage: find_cuts.py <project_dir> [--start a] [--end b] [--thr 18] [--sheet out.jpg] [--step 3]
Writes <project>/scripts/cuts_auto.json and prints cuts, shot lengths and the densest 20 s.
The result is a first pass: whip pans, flashes, dissolves and object wipes are missed or doubled.
Always check with --sheet (red bar = detected cut) and a 1-frame-step contact sheet of unclear spots."""
import argparse, json, pathlib
import numpy as np
from PIL import Image, ImageDraw

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("--start", type=int, default=0); ap.add_argument("--end", type=int)
    ap.add_argument("--thr", type=float, default=18); ap.add_argument("--sheet"); ap.add_argument("--step", type=int, default=3)
    a = ap.parse_args(); P = pathlib.Path(a.proj)
    last = a.end if a.end is not None else len(list((P / "frames").glob("f*.jpg"))) - 1
    fr = list(range(a.start, last + 1))
    th = np.array([np.asarray(Image.open(P / "frames" / f"f{f:04d}.jpg").convert("RGB").resize((64, 36), Image.BILINEAR)).astype(float) for f in fr])
    d = np.abs(th[1:] - th[:-1]).mean((1, 2, 3)); cuts = []
    for i in range(len(d)):
        nb = np.concatenate([d[max(0, i - 6):i], d[i + 1:i + 7]])
        if d[i] > a.thr and (len(nb) == 0 or d[i] > 3 * np.median(nb) + 4): cuts.append(fr[i + 1])
    (P / "scripts").mkdir(exist_ok=True); (P / "scripts" / "cuts_auto.json").write_text(json.dumps(cuts))
    gaps = [b - c for c, b in zip(cuts, cuts[1:])]
    print(len(cuts), "cuts:", cuts)
    if gaps: print("shot lengths (frames): median", sorted(gaps)[len(gaps) // 2], "shortest", min(gaps), "longest", max(gaps))
    busy = [(f, round(float(d[i]), 1)) for i, f in enumerate(fr[1:]) if d[i] > a.thr / 2 and f not in cuts]
    print(len(busy), "frames with strong change that are not counted as cuts (look at these by eye):", busy[:60])
    if a.sheet:
        show = fr[::a.step]; w0, h0 = Image.open(P / "frames" / f"f{fr[0]:04d}.jpg").size
        tw = 160; thh = int(tw * h0 / w0); cols = 15; rows = -(-len(show) // cols)
        im = Image.new("RGB", (cols * tw, rows * (thh + 12)), "white"); dr = ImageDraw.Draw(im)
        for i, f in enumerate(show):
            x, y = (i % cols) * tw, (i // cols) * (thh + 12)
            im.paste(Image.open(P / "frames" / f"f{f:04d}.jpg").convert("RGB").resize((tw, thh)), (x, y + 12))
            cut = any(f - a.step < c <= f for c in cuts)
            dr.text((x + 2, y), f"f{f}" + (" CUT" if cut else ""), fill="red" if cut else "black")
            if cut: dr.rectangle([x, y + 12, x + 3, y + 12 + thh], fill="red")
        im.save(a.sheet, quality=80); print(a.sheet)

if __name__ == "__main__":
    main()
