#!/usr/bin/env python3
"""Self-test for the Python tools. Needs no After Effects and no video: it draws its own frames.
Usage: python scripts/test_tools.py     (exit 0 = all passed)"""
import json, pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
def run(*args):
    r = subprocess.run([sys.executable, str(HERE / args[0]), *map(str, args[1:])], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr

def frame(path, f, shift=0):
    im = Image.new("RGB", (360, 640), (20, 30, 60)); d = ImageDraw.Draw(im)
    x = 40 + min(f, 10) * 10 + shift                      # white box slides right for 10 frames, then rests
    d.rectangle([x, 100, x + 79, 139], fill=(255, 255, 255))
    if f < 8: d.rectangle([60, 500, 199, 529], fill=(255, 255, 255))     # caption A
    else: d.rectangle([110, 500, 299, 529], fill=(255, 255, 255))        # caption B from f8
    d.rectangle([0, 0, 20, 200 + 20 * min(f, 6)], fill=(255, 255, 255))  # panel edge wipes down
    im.save(path)

def main():
    fails = []
    def check(name, ok, out=""):
        print(("ok   " if ok else "FAIL ") + name); 
        if not ok: fails.append(name); print(out)
    with tempfile.TemporaryDirectory() as tmp:
        P = pathlib.Path(tmp)
        for d in ("frames", "check", "scripts", "assets"): (P / d).mkdir()
        for f in range(16):
            frame(P / "frames" / f"f{f:04d}.jpg", f); frame(P / "check" / f"ae_f{f:04d}.png", f, shift=6 if f == 5 else 0)
        c, o = run("measure.py", "bbox", P, 0, 15, "--region", "30,90,360,150")
        check("bbox finds the moving box and its rest frame", c == 0 and o.splitlines()[0].startswith("0 (40, 100, 119, 139)") and o.strip().splitlines()[-1].startswith("10 (140"), o)
        c, o = run("measure.py", "changes", P, 0, 15, "--region", "30,490,360,540")
        check("changes finds the caption swap at f8", c == 0 and o.split()[:2] == ["8", "changed"], o)
        c, o = run("measure.py", "edge", P, 0, 15, "--cols", "2,14")
        check("edge follows the wipe and stops at f6", c == 0 and o.strip().splitlines()[-1].split()[0] == "6", o)
        c, o = run("measure.py", "compare", P, 0, 15, "--region", "30,90,360,150", "--rebuilt", "check")
        check("compare flags only the shifted frame f5", c == 0 and "1/16 frames differ" in o and o.startswith("5 "), o)
        c, o = run("contact_sheet.py", P, P / "check" / "sheet.jpg", "--step", "2")
        check("contact sheet written", c == 0 and (P / "check" / "sheet.jpg").exists(), o)
        c, o = run("compare_sheet.py", P, P / "check" / "cmp.jpg", 0, 5, 10)
        check("compare sheet written", c == 0 and (P / "check" / "cmp.jpg").exists(), o)
        c, o = run("wait_frames.py", P / "check", 16, "--timeout", "5")
        check("wait_frames sees 16 finished frames", c == 0, o)
        c, o = run("gen_jsx.py", "scene", P, HERE.parent / "assets" / "example_spec.json")
        js = P / "scripts" / "build_example.jsx"
        check("gen_jsx writes the example scene script", c == 0 and js.exists() and "__CFG__" not in js.read_text() and "__ROOT__" not in js.read_text(), o)
        bad = P / "scripts" / "bad.json"; bad.write_text(json.dumps({"id": "x", "comp": "c", "size": [1, 1], "fps": 30, "F0": 0, "F1": 1, "bg": {"file": "assets/none.png"}}))
        c, o = run("gen_jsx.py", "scene", P, bad)
        check("gen_jsx refuses a missing asset", c != 0 and "none.png" in o, o)
        Q = P / "cutproj"; (Q / "frames").mkdir(parents=True); (Q / "source").mkdir()
        for f in range(30):
            im = Image.new("RGB", (320, 180), [(20, 40, 160), (170, 30, 30), (30, 150, 60)][f // 10]); ImageDraw.Draw(im).rectangle([10 + f, 20, 60 + f, 70], fill=(240, 240, 240)); im.save(Q / "frames" / f"f{f:04d}.jpg")
        c, o = run("find_cuts.py", Q, "--sheet", Q / "cuts.jpg")
        check("find_cuts finds the two cuts at f10 and f20", c == 0 and json.loads((Q / "scripts" / "cuts_auto.json").read_text()) == [10, 20] and (Q / "cuts.jpg").exists(), o)
        (Q / "source" / "ref.mp4").write_bytes(b"x"); spec = Q / "scripts" / "SPEC_cuts.json"
        base = {"comp": "CUTS", "size": [320, 180], "fps": 24, "F0": 0, "F1": 29, "footage": "source/ref.mp4"}
        spec.write_text(json.dumps(dict(base, cuts=[[0, "start"], [10, "hard cut"], [20, "hard cut"]])))
        c, o = run("gen_jsx.py", "cuts", Q, spec)
        check("gen_jsx cuts", c == 0 and (Q / "scripts" / "build_cuts.jsx").exists(), o)
        spec.write_text(json.dumps(dict(base, cuts=[[5, "late start"], [10, "x"]])))
        c, o = run("gen_jsx.py", "cuts", Q, spec)
        check("gen_jsx refuses cuts that do not start at F0", c != 0, o)
        for kind, arg in (("project", None), ("practice", "RECREATE example"), ("dump", "RECREATE example")):
            c, o = run("gen_jsx.py", kind, P, *([arg] if arg else []))
            check(f"gen_jsx {kind}", c == 0, o)
        W = P / 'odd "name' / "dự án"; (W / "scripts").mkdir(parents=True)
        c, o = run("gen_jsx.py", "project", W); js = (W / "scripts" / "project_check.jsx").read_text() if c == 0 else ""
        check("gen_jsx escapes quotes and non-English letters in the project path", c == 0 and 'odd \\"name' in js and js.isascii(), o)
        tpl = "".join(f.read_text(encoding="utf-8") for f in (HERE.parent / "assets").glob("*_template.jsx"))
        check("templates name frames above 9999 in full and save only their own project", ".slice(-4)" not in tpl and ".save()" not in tpl.replace("pr.save()", ""), "")
    print("ALL PASSED" if not fails else f"{len(fails)} FAILED"); sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
