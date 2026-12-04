#!/usr/bin/env python3
"""Step 6. Side-by-side image: top row original frames, bottom row rebuilt frames, same frame numbers.
Usage: compare_sheet.py <project_dir> <out.jpg> <frame> [<frame> ...] [--rebuilt check] [--crop x0,y0,x1,y1] [--width 270]"""
import argparse, pathlib
from PIL import Image, ImageDraw

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("out"); ap.add_argument("frames", nargs="+", type=int)
    ap.add_argument("--rebuilt", default="check"); ap.add_argument("--crop"); ap.add_argument("--width", type=int, default=270)
    a = ap.parse_args(); proj = pathlib.Path(a.proj)
    o0 = Image.open(proj / "frames" / f"f{a.frames[0]:04d}.jpg")
    box = tuple(int(x) for x in a.crop.split(",")) if a.crop else (0, 0) + o0.size
    w = a.width; h = int(w * (box[3] - box[1]) / (box[2] - box[0]))
    im = Image.new("RGB", (len(a.frames) * w, 2 * h + 20), "white"); d = ImageDraw.Draw(im)
    for i, f in enumerate(a.frames):
        o = Image.open(proj / "frames" / f"f{f:04d}.jpg").convert("RGB").crop(box).resize((w, h))
        r = Image.open(proj / a.rebuilt / f"ae_f{f:04d}.png"); r.load()   # raises if After Effects is still writing the file
        im.paste(o, (i * w, 20)); im.paste(r.convert("RGB").crop(box).resize((w, h)), (i * w, 20 + h))
        d.text((i * w + 4, 4), f"f{f:04d} top original, bottom rebuilt", fill="black")
    im.save(a.out, quality=86); print(a.out)

if __name__ == "__main__":
    main()
