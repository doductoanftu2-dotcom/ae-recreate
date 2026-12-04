# Pitfalls seen in real builds

| Symptom | Cause | Fix |
|---|---|---|
| Every keyframe 1 frame off | After Effects counts frames from 1 | `gen_jsx.py project` sets count-from-0; check Project Settings > Time Display |
| No log after a run | scripts may not write files, or a dialog is open in After Effects | turn on "Allow Scripts to Write Files and Access Network"; close the dialog |
| Run hangs until timeout | modal dialog (missing font, missing footage, script alert) | ask the user to close it; never use `alert()` |
| Log shows odd characters or one long line | encoding / CR line ends | write with `f.encoding = "UTF-8"`; `run_jsx.py` converts CR |
| "image file is truncated", fewer PNGs than expected | `saveFrameToPng` returns before files are written | `wait_frames.py` before reading |
| Rebuilt frames brighter than the source | colour management (working space) or a graded plate | compare a flat colour patch on both; change the working space only with the user's OK |
| All comps gone after After Effects restarts | project was never saved | `gen_jsx.py project` first; scripts save a project inside P after each build; on `NOT SAVED` ask the user to save |
| Scene missing from the joined comp | scene was rebuilt (comp replaced) | rerun the join |
| Title right height, wrong width | font substituted (see log "asked X got Y") | install the font or report the stand-in |
| Letters vanish early on exit | dim animator leads on falling keys | lead only on rising keys; on falling keys dim at the same frame |
| Arrow shaft and head draw together | Trim Paths trims paths simultaneously | template sets trim type 2 (one after another); order `paths` in draw order |
| Black strip while background slides | plate smaller than the move | `bg.edgeFill: true` |
| Caption lingers 1 frame at a cut | `out` set to last visible frame | `out` = first frame it is gone |
| Caption swap not detected | same width as the previous one, or panel is white too | `measure.py changes`, tighter region |
| Zoom looks right at ends, wrong between | two keys + easing guessed | measure scale per frame, key every 2 to 4 frames |
| Text reveal smooth, original is choppy | original is stepped | hold keys at measured frames |
| Layer cannot be found by name in a script | display names differ by language | use match names for properties; layer names from the SPEC |
| Figma board half drawn or missing | a script that throws is rolled back whole | check the board exists; rerun in smaller pieces |

## Limits to state up front

- Rebuilds the edit (layout, timing, text, shapes, camera), not the footage. People, screen
  recordings and b-roll become still stand-ins unless the user supplies their own clips.
- Fonts are stand-ins unless the user owns and installs the originals.
- Anything passing behind a person needs rotoscoping: flagged, not built.
- Particle effects, 3D, heavy colour grading, complex transitions: described in the storyboard, not rebuilt.
- Works best on short videos (under about 60 s) built from text, shapes, panels and simple camera moves.
- A scene takes several rounds. Expect a first round that is visibly off.
- Run so far on five videos by one person, macOS, After Effects 2026. Windows launcher untested.

## Conduct

- Never save, close or delete the user's own projects, comps or files. Touch only what the scripts created.
- Never approve permission prompts for the user, never download a video from a site or bypass a login or bot check to get one: the user supplies the file.
- Do not put frames of the reference video into shared or public files without asking.
- When something cannot be verified (a restart, a lost file), say so; do not guess that it is fine.
