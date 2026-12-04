# Scene SPEC (`P/scripts/SPEC_<id>.json`)

One JSON file per scene. `gen_jsx.py scene` turns it into a build script. Full example:
`assets/example_spec.json`. Frames are video frame numbers (from 0), not comp-relative.

## Top level

| Field | Meaning |
|---|---|
| `id`, `comp` | short id (`"07"`), comp name (`"RECREATE 07 comment"`) |
| `size`, `fps`, `F0`, `F1` | `[w, h]`, frame rate, first and last frame of the scene |
| `speech`, `notes`, `open_questions` | free text, ignored by the builder; keep the Q items here |
| `bg` | `{file, pos: [[f, dx, dy]], edgeFill, cam}` plate or footage; `pos` = offset from centre; `edgeFill` adds a 112% copy underneath so sliding never shows black |
| `cam` | `[[f, scalePercent]]` zoom about the comp centre; makes a `CAM` null |
| `stills` | image layers: `{name, file, cx, cy, in, out, opacity, sc, pos, hold, cam}` |
| `clips` | panel images: `{file, in, out, cx, cy, name}`; never parented to CAM |
| `wipe` | `[[f, bottomEdgeY]]` mask on clips: visible from the top down to that y |
| `titles` | text fitted to a measured box (below) |
| `strokes` | drawn lines: `{name, paths: [[[x,y],...]], width, color, in, out, end, startTrim, opacity, hold}` |
| `captions` | `{name, font, size, color, pos: [x, y], k: [[f, "text"]], out, shadow, box: {h, pad, cy, color}}` |
| `solids` | full-frame colour: `{name, color, opacity: [[f, v]], in, out}` |
| `order` | layer names top to bottom; each is moved directly under the one before it |
| `check` | at least 6 frames to export: start, middle, end, and fast motion |

Key lists are `[[frame, value], ...]`. Colours are 0 to 1 RGB. `in` / `out` are frames; `out` is the
first frame the layer is gone.

## Titles

| Field | Meaning |
|---|---|
| `name`, `text`, `font`, `size`, `color`, `italic`, `glow` | `font` = PostScript name; check the log line "font asked X got Y" |
| `cx, cy, w, h` | centre and size of the measured bbox at rest; the text is scaled to fit it |
| `start` | `[[f, percent]]` reveal: units after `percent` are hidden. 4 letters -> 25, 50, 75, 100. Falling values make units leave |
| `basedOn` | 1 = characters, 3 = words |
| `dimStart`, `dimColor` | same shape as `start`: units after it are tinted (dim phase before bright) |
| `dy` | `[[f, offsetY]]` slide relative to `cy` |
| `pos`, `sc`, `opacity` | `[[f, x, y]]`, `[[f, percentOfFittedSize]]`, `[[f, v]]` |
| `hold` | true = stepped keys for `dy`, `pos`, `sc`, `opacity` |
| `cam` | false = stay out of the CAM null |

## Flags

The builder reads only numbers. Keep the flags next to them for people and for the next model:
add `"fl": {"cx": "M", "start": "M", "dy": "I"}` on any item, and list every `Q` in `open_questions`.

## Rules

- Names are unique and identical in SPEC, storyboard and After Effects.
- A fix found at step 6 or 7 is written into the SPEC first, then the script is regenerated.
- What the template cannot express (effects, expressions, 3D): see `references/build.md`.
