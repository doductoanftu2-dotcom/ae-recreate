#!/usr/bin/env python3
"""Step 1. Read a video's specs and split it into frames/f0000.jpg, f0001.jpg ... (frames count from 0).
Usage: split_frames.py <video> <project_dir>      Needs ffmpeg and ffprobe on PATH."""
import json, subprocess, sys, pathlib

def probe(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                          "stream=width,height,r_frame_rate,nb_read_frames,duration", "-of", "json", str(video)],
                         capture_output=True, text=True, check=True).stdout
    s = json.loads(out)["streams"][0]
    a, b = s["r_frame_rate"].split("/")
    return {"width": s["width"], "height": s["height"], "fps": round(int(a) / int(b), 3),
            "frames": int(s["nb_read_frames"]), "duration": round(float(s.get("duration", 0)), 3)}

def main():
    video, proj = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    for d in ("source", "frames", "assets", "check", "scripts"):
        (proj / d).mkdir(parents=True, exist_ok=True)
    info = probe(video)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-start_number", "0", "-q:v", "2",
                    str(proj / "frames" / "f%04d.jpg")], check=True)
    info["written"] = len(list((proj / "frames").glob("f*.jpg")))
    (proj / "scripts" / "video.json").write_text(json.dumps(info, indent=1))
    print(json.dumps(info))
    if abs(info["written"] - info["frames"]) > 1:
        print("WARNING: frame count on disk differs from the video's frame count", file=sys.stderr)

if __name__ == "__main__":
    main()
