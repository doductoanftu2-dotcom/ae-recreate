#!/usr/bin/env python3
"""Run a .jsx file in the After Effects that is already open, then print the log the script wrote.
Usage: run_jsx.py <script.jsx> [--log <file.log>] [--timeout 300]
macOS: AppleScript DoScriptFile. Windows: AfterFX.exe -r (untested by the authors of this skill).
No log after the run usually means After Effects is showing a dialog, or scripts may not write files
(Settings > Scripting & Expressions > Allow Scripts to Write Files and Access Network)."""
import argparse, glob, os, pathlib, platform, subprocess, sys, time

def esc(p):   # AppleScript string literal
    return str(p).replace("\\", "\\\\").replace('"', '\\"')

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("jsx"); ap.add_argument("--log"); ap.add_argument("--timeout", type=int, default=300)
    a = ap.parse_args(); jsx = pathlib.Path(a.jsx).resolve()
    guess = {"build_join.jsx": "build_join.log", "export_frames.jsx": "export_frames.log", "project_check.jsx": "project_check.log"}  # other scripts log to <name>.log
    log = pathlib.Path(a.log) if a.log else jsx.with_name(guess.get(jsx.name, jsx.stem + ".log"))
    if log.exists(): log.unlink()
    if platform.system() == "Darwin":
        apps = sorted(x for x in glob.glob("/Applications/Adobe After Effects */Adobe After Effects *.app") if "Render Engine" not in x)
        if not apps: sys.exit("After Effects not found in /Applications")
        name = os.environ.get("AE_APP_NAME") or pathlib.Path(apps[-1]).stem
        r = subprocess.run(["osascript", "-e", f"with timeout of {a.timeout} seconds", "-e",
                            f'tell application "{name}" to DoScriptFile "{esc(jsx)}"', "-e", "end timeout"], capture_output=True, text=True)
        if r.returncode: print(f"osascript ({name}): {r.stderr.strip()}", file=sys.stderr)
    elif platform.system() == "Windows":
        exe = os.environ.get("AE_EXE") or next(iter(sorted(glob.glob(r"C:\Program Files\Adobe\Adobe After Effects *\Support Files\AfterFX.exe"), reverse=True)), None)
        if not exe: sys.exit("AfterFX.exe not found; set AE_EXE")
        subprocess.run([exe, "-r", str(jsx)], timeout=a.timeout)
    else: sys.exit("After Effects runs on macOS and Windows only")
    for _ in range(20):
        if log.exists(): break
        time.sleep(0.5)
    if not log.exists(): sys.exit(f"NO LOG at {log}: check After Effects for an open dialog and the write-files setting")
    text = log.read_text(encoding="utf-8", errors="replace").replace("\r", "\n"); print(text)
    if "DONE" not in text or "ERROR" in text: sys.exit(1)

if __name__ == "__main__":
    main()
