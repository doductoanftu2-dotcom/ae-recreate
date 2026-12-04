#!/usr/bin/env python3
"""Fill an After Effects script template with a JSON config and write it into <project>/scripts/.
  gen_jsx.py scene   <project_dir> <SPEC_scene.json>    -> scripts/build_<id>.jsx
  gen_jsx.py join    <project_dir> <join.json>          -> scripts/build_join.jsx
  gen_jsx.py export  <project_dir> <export.json>        -> scripts/export_frames.jsx
  gen_jsx.py cuts    <project_dir> <SPEC_cuts.json>     -> scripts/build_cuts.jsx (one layer per shot)
  gen_jsx.py project <project_dir> [file.aep]           -> scripts/project_check.jsx
  gen_jsx.py practice <project_dir> "<comp name>"       -> scripts/practice.jsx (copy of the comp, keyframes removed)
  gen_jsx.py dump    <project_dir> "<comp name>"        -> scripts/dump.jsx (keyframes -> scripts/keys_<comp>.json)
Config shapes: references/spec.md (scene) and the header comment of each template in assets/."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent.parent / "assets"
NEED = {"scene": ["id", "comp", "size", "fps", "F0", "F1"], "join": ["comp", "size", "fps", "frames", "scenes"],
        "export": ["comp", "fps", "F0", "ranges", "dir"], "project": ["file"], "practice": ["comp"], "dump": ["comp"],
        "cuts": ["comp", "size", "fps", "F0", "F1", "footage", "cuts"]}
OUT = {"join": "build_join.jsx", "export": "export_frames.jsx", "project": "project_check.jsx", "practice": "practice.jsx", "dump": "dump.jsx", "cuts": "build_cuts.jsx"}

def main():
    if len(sys.argv) < 3 or sys.argv[1] not in NEED: sys.exit(__doc__)
    kind, proj = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
    if kind in ("practice", "dump") and len(sys.argv) < 4: sys.exit("give the comp name")
    if kind == "project": cfg = {"file": sys.argv[3] if len(sys.argv) > 3 else "recreate.aep"}
    elif kind in ("practice", "dump"): cfg = {"comp": sys.argv[3]}
    else: cfg = json.loads(pathlib.Path(sys.argv[3]).read_text(encoding="utf-8"))
    missing = [k for k in NEED[kind] if k not in cfg]
    if missing: sys.exit(f"config is missing: {', '.join(missing)}")
    if kind == "scene":
        for group in ("titles", "stills", "strokes", "captions", "solids"):
            names = [x.get("name") for x in cfg.get(group, [])]
            if None in names or len(set(names)) != len(names): sys.exit(f"every item in '{group}' needs a unique name")
        files = [cfg.get("bg", {}).get("file")] + [x["file"] for x in cfg.get("stills", []) + cfg.get("clips", [])]
        gone = [f for f in files if f and not (proj / f).exists()]
        if gone: sys.exit("files not found in the project folder: " + ", ".join(gone))
    if kind == "cuts":
        if not (proj / cfg["footage"]).exists(): sys.exit("footage not found in the project folder: " + cfg["footage"])
        fs = [c[0] for c in cfg["cuts"]]
        if not fs or fs[0] != cfg["F0"] or fs != sorted(set(fs)) or fs[-1] > cfg["F1"]: sys.exit("cuts must start at F0, rise strictly and stay within F1")
    (proj / "scripts").mkdir(exist_ok=True); (proj / "check").mkdir(exist_ok=True)
    root = proj.as_posix() + "/"
    src = (HERE / f"{kind}_template.jsx").read_text(encoding="utf-8")
    out = proj / "scripts" / (f"build_{cfg['id']}.jsx" if kind == "scene" else OUT[kind])
    # json.dumps gives valid, pure-ASCII JavaScript literals: quotes, backslashes and non-English letters in paths or text are escaped
    out.write_text(src.replace("__CFG__", json.dumps(cfg)).replace("__ROOT__", json.dumps(root)), encoding="utf-8")
    print(out)

if __name__ == "__main__":
    main()
