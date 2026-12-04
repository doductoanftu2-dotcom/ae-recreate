# Steps 6 and 7: compare, fix, motion

## Step 6 loop (stills)

1. `python scripts/compare_sheet.py P P/check/compare-<id>-round1.jpg <check frames>` (add `--crop` for detail).
2. Look at the image. Then measure both sides, do not trust the eye for position:
   `measure.py bbox P a b ...` on `frames`, and the same with `--src check` on the rebuilt frames.
3. Write the differences as a table: layer, frame, original, rebuilt, delta.
4. Fix the SPEC (not the .jsx), regenerate, rebuild, new round number. Keep every round's image.
5. Stop when every check frame is within 8 px, brightness and tint match, events land on SPEC frames.

Typical first-round differences and causes:
- Everything brighter or tinted: project working space is on, or the plate came from a graded frame.
- A title the right height but wrong width: stand-in font. Keep the box, report it.
- A layer present 1 frame too long or short: `out` is the first frame it is gone, not the last visible.
- Black strip at an edge while the background slides: set `bg.edgeFill`.
- Wrong stacking: add `order`.

## Step 7 (motion)

Check frames catch layout, not motion. For every stretch where something moves or text reveals:

1. Join the scenes, export every frame of the stretch to `check/motion/` (see `references/build.md`).
2. `python scripts/measure.py compare P a b --mask <colour> --region <box> --rebuilt check/motion --tol 3`
   It lists frames where the moving thing's bbox differs between original and rebuild.
3. Read the pattern:
   - off by a constant number of frames -> shift the keys;
   - right at both ends, wrong in between -> interpolation is wrong (see rules);
   - original value repeats for 2 to 4 frames -> it is stepped: set `hold`, key every step;
   - bright mask misses frames at the start of a reveal -> dim phase: add `dimStart`.
4. Fix the SPEC, rebuild the scene, rerun the join, export again, compare again.
5. Also export 3 frames each side of every join: captions and layers that linger 1 frame show up there.
6. Ask the user to play the joined comp against the original at full speed with sound. A motion is
   not done until they have watched it. Do not claim it "looks the same" from stills.

## Motion rules

1. A keyframe goes only where the motion changes character: starts, stops, turns, hits something.
2. Ease where the object rests. Keep it sharp where it hits something or is cut off.
3. A move the viewer should follow takes about 6 to 12 frames at 30 fps. Shorter reads as a pop.
4. Dense measured keys (one every 2 to 4 frames) with linear interpolation reproduce a curve
   faithfully. For teaching, replace them later with few keys + easing and compare again.
5. Hand-drawn looks (marker text, scribbles, doodle arrows) are stepped: hold keys.
6. Two equal keys with bezier interpolation can overshoot between them. Use linear or hold there.

## Report after each round

What matches (with numbers), what differs (with numbers), what is a stand-in, what was inferred,
which image to open. Then what the next round will change. Short, in the user's language.
