# Teaching from the rebuild

The rebuilt project is the answer key. The user learns by keying it themselves and being graded on
their keyframes. Offer this after step 7, or as soon as one scene is done if the user wants to start.

## Order

- Follow the video from frame 0, one scene per session. Teach whatever that scene needs. Do not
  group lessons by property (all Opacity, then all Position): it makes the user jump around the timeline.
- Start with the shortest scene that has one clear move.

## One session

1. **Walk through.** Open the scene comp. For each layer, bottom to top: what it is, what it does,
   which properties are keyed and why. Three or four sentences each, no number dumps.
2. **Show the move as a picture.** Path map with numbered points + a small chart of keyframes per
   row (Figma, or an image made with PIL). Beginners understand a drawing faster than a table.
3. **Make the practice comp.**
   `python scripts/gen_jsx.py practice P "<scene comp name>"` then `run_jsx.py P/scripts/practice.jsx`
   -> `<scene comp name> PRACTICE`: same layers, every keyframe removed, values left at the resting state.
4. **Give the exercise.** Which layers, which properties, how many keys, on which frames the events
   happen. Give event frames, let the user choose the easing.
5. **Grade.** When the user says done:
   `gen_jsx.py dump P "<comp> PRACTICE"` + `run_jsx.py P/scripts/dump.jsx` -> `P/scripts/keys_<comp>.json`;
   dump the answer comp the same way; compare key by key.
   Report as a table: row, user's value, answer, verdict. Then export the same frames from both
   comps and make a compare sheet so the user sees the difference.
6. **Fix one thing at a time.** Name the single biggest error, explain why it looks wrong, let the
   user redo that row. Grade again.

## How to explain

- Praise what is right first, with the number that proves it. Then the error, plainly.
- Everyday pictures over terms: ease influence = how gently the throttle opens; a 30 cm drop takes
  about 7 frames at 30 fps, which is why a 7-frame fall looks right.
- When the user says they do not understand numbers, stop sending numbers: draw it or key a sample
  in a comp named `<comp> SAMPLE` and let them inspect it.
- Give the rule behind the value so they can do the next one alone (the six motion rules in
  `references/compare.md`).
- Frames, not keys: "7 frames" is a duration with one key at each end.

## Mistakes beginners make (check for these when grading)

| Seen in the dump | What happened |
|---|---|
| every key 1 frame late | timeline counts from 1 |
| value dips or flips between two equal keys | auto-bezier overshoot; set linear or hold |
| rounded corners squashed | used Scale instead of the shape's Size |
| colour or opacity changes in 1 frame | second key placed next to the first |
| most of the distance covered in 1 frame, then stillness | keys right, easing handles pulled too far |
| position right, layer in the wrong place | keyed the child while the parent also moves |
| 7 keys on one bounce | read "7 frames" as "7 keys" |

## After the scene

Ask the user to rebuild the same move on their own text or logo. Copying the reference is study;
their own version is what they can publish.
