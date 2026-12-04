# Footage-heavy videos: the cut-rhythm route

Music videos, vlogs, film scenes, ads shot on camera: almost every frame is filmed or 3D footage.
Layers cannot be rebuilt from measurements, so do not run steps 3 to 7 on them. What can be learned
is the **cutting**: how long each shot lasts, where the very short shots sit, how shots are joined.

## Tell the user first

Before any work, say plainly: this video is mostly footage; the result will be the reference video
cut into one layer per shot with notes, not a rebuilt edit. Text cards or graphic sections inside it
(titles, credits, lower thirds) can still go through the normal seven steps as separate scenes.
Offer a 20 to 30 second stretch rather than the whole video.

## Steps

1. Split frames as usual. If the file is not H.264 (check `ffprobe`; AV1 and VP9 are common from
   video sites), make an H.264 copy for After Effects:
   `ffmpeg -i in.mp4 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac source/ref-h264.mp4`
2. `python scripts/find_cuts.py P --sheet P/check/cuts-all.jpg` -> first-pass cuts + densest 20 s.
3. Pick the stretch with the user. Start and end it on a cut.
4. Check by eye. `find_cuts.py P --start a --end b --sheet P/check/cuts-window.jpg`, then a
   1-frame-step `contact_sheet.py` over every unclear spot and over the "strong change" frames it lists.
   In a real run the detector missed 3 of 22 cuts and doubled 2. Typical errors:
   - whip pan or motion blur into a new shot: missed -> add the first clean frame of the new shot;
   - 1 to 3 frame flash or insert: counted twice or with a stray cut in the middle -> one cut in, one cut out;
   - dissolve or fade: reported as a cut at the brightest jump -> one cut, note the fade range;
   - object or light wipe: missed -> cut where the new shot first shows, note the wipe range;
   - strobe sections: many false cuts -> treat as one shot, note "strobe".
5. Write `P/scripts/SPEC_cuts.json`:
   `{"comp": "CUTS f1793-f2263", "size": [w, h], "fps": 24, "F0": a, "F1": b, "footage": "source/ref-h264.mp4",
     "cuts": [[a, "hard cut"], [1807, "hard cut"], [1970, "whip: 1 blurred frame"]], "check": [frames at and before cuts]}`
   Notes in the user's language. Name the transition type: hard cut, jump cut, match cut, whip, flash insert, dissolve, wipe.
6. `python scripts/gen_jsx.py cuts P P/scripts/SPEC_cuts.json` then `run_jsx.py P/scripts/build_cuts.jsx`.
7. Verify alignment: each exported `check/ae_fNNNN.png` must match `frames/fNNNN.jpg` better than
   its neighbours f-1 and f+1 (mean pixel difference). An offset of 1 means a frame-rate or start-time error.

## What the user gets

One layer per shot in a staircase (name = start frame + length, label colour by length: red up to
6 frames, yellow up to 20), a marker on every cut with the transition note, an on-screen note
layer, the original audio. Scrubbing it shows the rhythm directly.

## Report

- Shot count, typical length, the shortest shots and what they are used for (accents).
- Each non-hard-cut transition with its frame range.
- What is only annotated, not rebuilt (transitions, effects).
- Beat sync: claim it only if measured. Tempo estimates from audio can be off by a factor of 1.5 or 2;
  if cuts do not land on the estimated grid, say the tempo is unknown rather than guess.

## Teaching from it

Ask the user to recut the same stretch from the uncut H.264 file in a new comp using only the
length list, then compare their layer in/out frames with the answer comp (`gen_jsx.py dump` does not
list in/out points: read them from the build log). Then have them apply the same lengths to their own footage.
