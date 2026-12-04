---
name: ae-recreate
description: Rebuild a short reference video as an editable After Effects project, scene by scene, so a beginner can take it apart and learn how it was edited. Splits the video into frames, measures every layer and keyframe on the pixels, writes a SPEC and storyboard, builds comps in After Effects by script, compares frame by frame, then teaches from the result. This skill should be used when the user gives a video file (or a link, in which case ask them for the file) and says "follow the skill pack", "help me learn to edit this video in After Effects", "recreate / rebuild / break down this video in AE", "phân tích video mẫu", "dựng lại video này trong After Effects".
version: 0.1.0
---

# AE Recreate

Turn one reference video into: a project folder of numbered frames, a SPEC per scene (every layer and
keyframe as numbers), a storyboard, one After Effects comp per scene plus a joined comp with the
reference audio, and comparison images that prove how close the rebuild is.

The user is usually a beginner. Reply in the user's language, in plain words. After each step say
what now exists, what was checked, and what is not done. Never report "done" because a script ran.

## Requirements

Claude with a shell on the user's machine (Claude Code or the Claude desktop Code tab), After Effects
open, ffmpeg, Python 3 with `scripts/requirements.txt`. Check all of it first: `references/setup.md`.

## Ground rules

1. **The user supplies the video file.** Do not download videos from links or video sites: if the
   user gives only a link, ask them to save the video themselves and give the file. Rebuilding
   someone else's video is for study; tell the user to publish only with their own footage, text and brand.
2. **Save first.** Before the first build, make sure the After Effects project is a saved file
   (`gen_jsx.py project`). The build scripts save after every round, but only a project file inside `P`.
   If the log says `NOT SAVED`, the open project is the user's own: ask them to save it. Unsaved comps die with the app.
3. **Never invent a number.** Every value carries a flag: `M` measured on the frame, `I` inferred,
   `Q` unknown. Collect `Q` items and ask the user. Do not fill them in.
4. **Frames count from 0.** Positions are layer centres in comp px, origin top left.
5. **One scene at a time**, shortest first. Every change goes through the SPEC, then the script.
6. **Done** = check frames within 8 px, no brightness or tint difference side by side, events on the
   SPEC's frames, and the user has watched the motion at real speed.
7. **Say what is a stand-in.** Fonts, people, screen recordings and moving clips are usually
   stand-ins. List them in every report.

## Triage (after step 1, before anything else)

Look at the contact sheet. If the video is mostly **filmed or 3D footage** (music video, vlog, film,
camera ad) with little text or graphics, the seven steps do not apply: say so plainly and switch to
the cut-rhythm route in `references/cuts.md` (`scripts/find_cuts.py`, `gen_jsx.py cuts`).
The seven steps fit videos built from text, shapes, panels, captions and simple camera moves.

## The seven steps

`P` = project folder (ask where, or create one next to the video). Scripts live in this skill's `scripts/`.

1. **Split.** `python scripts/split_frames.py <video> P` then `python scripts/contact_sheet.py P P/check/sheet.jpg`.
   Check frames = duration x fps (+-1). Look at the sheet.
2. **Scenes by speech.** Transcribe with word timings if a speech-to-text tool is installed, else read
   on-screen captions from the sheets. One spoken idea = one scene, back to back, no gaps. Use word
   timings only to split scenes: on-screen text often lags speech by 3 to 16 frames.
3. **Measure one scene.** List layers by role, then measure each on the pixels with
   `scripts/measure.py`. Method and traps: `references/measure.md`.
4. **SPEC and storyboard.** Write `P/scripts/SPEC_<id>.json` (`references/spec.md`) and the
   storyboard (`references/storyboard.md`). The SPEC must be enough to build without the video.
5. **Build.** `python scripts/gen_jsx.py scene P P/scripts/SPEC_<id>.json` then
   `python scripts/run_jsx.py P/scripts/build_<id>.jsx`. Read the log: layer order, fonts, errors.
   Details and what the template cannot do: `references/build.md`.
6. **Compare and fix.** `python scripts/compare_sheet.py P P/check/compare-<id>.jpg <check frames>`,
   look at the image, measure both versions, fix the SPEC, rebuild. Loop: `references/compare.md`.
7. **Motion.** Join the scenes (`gen_jsx.py join`), export every frame of the moving stretches
   (`gen_jsx.py export`), run `measure.py compare`, fix timing and interpolation, then ask the user to
   play the joined comp against the original. `references/compare.md`.

After step 7, or whenever the user wants to learn rather than watch: `references/teach.md`.

## References

- `references/setup.md` - first-run checks, After Effects settings, folders, getting the video
- `references/measure.md` - how to measure layers, camera moves, captions, reveals
- `references/spec.md` - scene SPEC fields with an example (`assets/example_spec.json`)
- `references/storyboard.md` - storyboard sections, Figma or Markdown
- `references/build.md` - running scripts, reading logs, extending the template
- `references/compare.md` - steps 6 and 7, tolerances, motion rules
- `references/cuts.md` - footage-heavy videos: cut detection, checking by eye, cut-rhythm timeline
- `references/pitfalls.md` - symptoms and fixes seen in real builds, current limits
- `references/teach.md` - turning the build into lessons for the user
