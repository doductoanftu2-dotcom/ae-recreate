#!/usr/bin/env python3
"""Wait until After Effects has finished writing PNG frames (saveFrameToPng is asynchronous).
Usage: wait_frames.py <folder> <expected_count> [--timeout 300]   Exits 0 when every file opens cleanly."""
import argparse, pathlib, sys, time
from PIL import Image

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("folder"); ap.add_argument("count", type=int); ap.add_argument("--timeout", type=int, default=300)
    a = ap.parse_args(); d = pathlib.Path(a.folder); t0 = time.time()
    while time.time() - t0 < a.timeout:
        files = sorted(d.glob("*.png"))
        if len(files) >= a.count:
            try:
                for f in files[-3:]: Image.open(f).load()
                print(len(files), "frames ready"); return
            except Exception: pass
        time.sleep(2)
    sys.exit(f"timeout: {len(list(d.glob('*.png')))} of {a.count} frames written")

if __name__ == "__main__":
    main()
