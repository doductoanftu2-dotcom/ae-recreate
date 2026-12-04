# Step 3: measure a scene on the pixels

Goal: every position, size and frame number in the SPEC comes from a measurement. Look at frames
first (contact sheets), then measure with `scripts/measure.py`, then look again.

## Order of work

1. Close-up sheets of the scene: `contact_sheet.py P out.jpg --start a --end b --step 2 --crop ... --scale 0.4`.
2. List layers by role, named like `TEXT save`, `CAPTION plain`, `PANEL clip`, `SCRIBBLE arrow`, `BG footage`, `CAM`.
   Record stacking order. Count things on one frame: the count must equal the layer list.
3. Camera first, layers second (below).
4. Per layer: resting bbox, then the frames where it appears, changes, leaves.
5. Flag every value M / I / Q.

## measure.py recipes

| Need | Command |
|---|---|
| Where and when a white title sits | `measure.py bbox P a b --mask white --region x0,y0,x1,y1` |
| Coloured title | `--mask "r>200,g>185,b<120"` (sample the colour first) |
| Letter-by-letter reveal | same bbox command: the right edge jumps on each new letter; those frames are the keys |
| Caption swaps | `measure.py changes P a b --mask white --region <caption band>` |
| Panel wiping in or out | `measure.py edge P a b --cols 2,14 --mask white` (pick columns that are plain panel colour) |
| Slide-in | bbox top or left per frame; record the offset from the resting value |

Keep regions tight. A region that includes a bright object behind the text gives a false bbox.

## Camera (whole frame zooms or slides)

Pick a small fixed feature of the footage (a lamp, a corner), measure its bbox on every frame.
Scale = feature width / width at rest. Offset = how far its centre moved after undoing the scale.
Put the result in `cam` (zoom about the comp centre) or `bg.pos` (slide). Then pick ONE reference
frame where scale is 100 and record all static positions at that frame.

## Background

- Clean footage available: use it.
- Text sits on the footage for the whole scene (talking head): cut a still plate from another frame
  where that area is clean, clone out leftovers, flag `Q` as a stand-in.
- Screen recordings and moving clips: one still per clip, and one more per scroll step or big
  in-clip change. Smear out any caption baked into the still.

## Traps seen in real builds

- Speech timings are not keyframe timings. Measure on the picture.
- Hand-drawn text and scribbles often animate in steps (same value for 2 to 4 frames). Record the
  frames where the value changes and mark the track `hold`.
- Bright letters may show a dim tint 1 to 3 frames before turning bright. A brightness mask misses
  the dim phase: look at a 1-frame-step sheet.
- Two captions of the same width hide a swap from width-based detection. Use `changes`.
- Dark clips break "black box" detection. Detect the text, not the box.
- An element hidden behind another cannot be measured: flag `I`, say why.
- Text behind the presenter (hand passes in front) needs rotoscoping. Flag it; do not fake it.
