# Step 5: build in After Effects by script

## Commands

```
python scripts/gen_jsx.py scene P P/scripts/SPEC_<id>.json    # -> P/scripts/build_<id>.jsx
python scripts/run_jsx.py P/scripts/build_<id>.jsx            # runs it, prints P/scripts/build_<id>.log
python scripts/wait_frames.py P/check <number of check frames>
```

`gen_jsx.py` refuses a SPEC with missing fields, duplicate names or missing asset files.
`run_jsx.py` exits 1 when the log has no `DONE` or has `ERROR`.

## Read the log every time

- `ERROR line N: ...` : the build stopped half way. Fix, rerun. Never report a half-built comp.
- `<name> font asked X got Y` : X is not installed, After Effects substituted Y. Tell the user;
  the title is still scaled to the measured box, but letter widths will differ.
- `... fail ...` lines : one feature was skipped (glow, shadow, hold). Say which.
- Layer list at the end: top to bottom, `<- CAM` marks parented layers. Compare with the storyboard order.
- `saved ...` or `NOT SAVED ...` : the project file state after the build. `NOT SAVED` means the open
  project has no file, or its file is outside `P` (the user's own project). Ask the user to save it.

## What the script does

- Deletes only the comp named in the SPEC and its `<comp> assets` folder, then rebuilds. Rerun freely.
  Never delete or rename anything else in the user's project.
- Stacking, bottom to top: CAM, BG (+ edge fill), stills, clips, titles, strokes, captions (+ boxes), solids.
  `"order": ["A", "B", "C"]` in the SPEC restacks those layers: B directly under A, C under B.
- Comp timeline shows video frame numbers (`displayStartFrame = F0`).
- Exports the `check` frames to `P/check/ae_fNNNN.png`. Export is asynchronous: wait (third command)
  before opening the images, or they are missing or cut off.
- Saves the project only when its file is inside `P` (the one `gen_jsx.py project` created). It never
  saves a project the user opened from somewhere else: their unsaved changes are theirs to save.

## Join and export (step 7)

```
P/scripts/join.json   = {"comp": "RECREATE FULL", "size": [w, h], "fps": 30, "frames": N,
                         "scenes": [["RECREATE 01 hook", 0], ["RECREATE 02 ...", 149]],
                         "audio": "source/reference.mp4", "check": [frames around each join]}
python scripts/gen_jsx.py join P P/scripts/join.json && python scripts/run_jsx.py P/scripts/build_join.jsx

P/scripts/export.json = {"comp": "RECREATE FULL", "fps": 30, "F0": 0, "ranges": [[149, 256]], "dir": "check/motion/"}
python scripts/gen_jsx.py export P P/scripts/export.json && python scripts/run_jsx.py P/scripts/export_frames.jsx
python scripts/wait_frames.py P/check/motion <frame count>
```

Rebuilding a scene replaces its comp, so the joined comp loses that layer: rerun the join after any scene rebuild.
For one scene comp use its own name and `"F0": <scene F0>`.

## Beyond the template

The template covers: plates, stills, panel clips with a wipe, fitted titles with reveal / dim / slide /
scale, drawn strokes with Trim Paths, swapping captions with a box, colour solids, a zoom null.

Not covered: blur and other effects, expressions, masks on titles, shape layers other than strokes,
3D, time remap, rotoscoping, real video footage inside panels.

To add one: `build_<id>.jsx` is generated, so do not hand-edit it. Instead write
`P/scripts/extra_<id>.jsx` that finds the comp and layer by name and adds the feature, keep the same
log pattern (`f.encoding = "UTF-8"`, last line `DONE`), run it after the build, and record the values
in the SPEC under `extras` so the storyboard stays the source of truth. Rerun it after every rebuild.

ExtendScript rules that save time:
- ES3 only: `var`, no arrow functions, no `let`, no template strings, no trailing commas, no JSON object in old versions.
- Find properties by match name (`ADBE Text Percent Start`), not display name: display names are localised.
- Wrap optional features in `try / catch` and log the failure; one missing effect must not kill the build.
- Never call `alert()` or open a dialog: it blocks the script and the next run hangs.
- Text: set style through `Source Text` value (`TextDocument`), then `setValue`.
