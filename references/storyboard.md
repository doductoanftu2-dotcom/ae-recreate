# Step 4: storyboard

The storyboard is the SPEC drawn for a person. One board per scene, eight sections. With a Figma
connector, draw it in the user's Figma file. Without one, write `P/storyboard/scene-<id>.md` with the
same sections and embed the sheets from `P/check/`.

| # | Section | Content |
|---|---|---|
| 00 | How to read | frames from 0, positions = layer centre in comp px, flags M / I / Q |
| 01 | Scene | the spoken sentence, what appears, where the eye goes |
| 02 | State frames | 2 to 4 key frames drawn at comp size from real layers, layer names = After Effects names |
| 03 | Timeline chart | rows = layers, columns = frames, a dot per keyframe, a bar for the layer's life |
| 04 | Keyframe table | every track as `frame: value`, with its flag; pointer to the SPEC file |
| 05 | Build notes | layer order bottom to top, traps for this scene, list of check frames |
| 06 | Open questions | every Q and every stand-in |
| 07 | Source frames | pointer to the frame strip or comparison image |

## Rules

- Numbers on the board are copied from the SPEC, never typed twice by hand from memory.
- Section 02 uses simple rectangles and text, not screenshots of the reference video. Do not upload
  the reference frames to a shared file without asking: they are someone else's footage.
- Write the board in the user's language. Layer names stay in English, matching the SPEC.
- A Figma script that throws is rolled back entirely: after an error, confirm the board exists before continuing.
- After a fix at step 6 or 7, update section 04 too.

## Checks before building

- Section 02 next to the original frame: same layout by eye.
- Every row of section 03 exists in the SPEC, same name.
- Section 05 lists at least 6 check frames.
- Section 06 has nothing that blocks the build.
