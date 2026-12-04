#!/usr/bin/env python3
"""Thumbnails of frames with frame-number labels, to see a stretch of video at a glance.
Usage: contact_sheet.py <project_dir> <out.jpg> [--step 10] [--start 0] [--end N] [--frames 3,8,20]
                        [--crop x0,y0,x1,y1] [--scale 0.2] [--cols 12] [--src frames|check|check/motion]"""
import argparse, pathlib
from PIL import Image, ImageDraw

def path(proj, src, f):
    return proj / src / (f"f{f:04d}.jpg" if src == "frames" else f"ae_f{f:04d}.png")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("proj"); ap.add_argument("out")
    ap.add_argument("--step", type=int, default=10); ap.add_argument("--start", type=int, default=0); ap.add_argument("--end", type=int)
    ap.add_argument("--frames"); ap.add_argument("--crop"); ap.add_argument("--scale", type=float, default=0.2)
    ap.add_argument("--cols", type=int, default=12); ap.add_argument("--src", default="frames")
    a = ap.parse_args(); proj = pathlib.Path(a.proj)
    if a.frames: fr = [int(x) for x in a.frames.split(",")]
    else:
        end = a.end if a.end is not None else len(list((proj / "frames").glob("f*.jpg"))) - 1
        fr = list(range(a.start, end + 1, a.step))
    first = Image.open(path(proj, a.src, fr[0]))
    box = tuple(int(x) for x in a.crop.split(",")) if a.crop else (0, 0) + first.size
    w, h = int((box[2] - box[0]) * a.scale), int((box[3] - box[1]) * a.scale)
    rows = (len(fr) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * w, rows * (h + 16)), "white"); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(fr):
        x, y = (i % a.cols) * w, (i // a.cols) * (h + 16)
        sheet.paste(Image.open(path(proj, a.src, f)).convert("RGB").crop(box).resize((w, h)), (x, y + 16))
        d.text((x + 3, y + 2), f"f{f:04d}", fill="black")
    sheet.save(a.out, quality=88); print(a.out, len(fr), "frames")

if __name__ == "__main__":
    main()
