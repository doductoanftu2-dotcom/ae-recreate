# Setup (run once per machine, check once per video)

## Checks before step 1

| Check | How | If missing |
|---|---|---|
| ffmpeg, ffprobe | `ffmpeg -version` | ask to install (brew / winget) |
| Python 3 + deps | `python -m venv P/.venv` then `pip install -r scripts/requirements.txt` | create the venv, do not touch system Python |
| After Effects open | macOS: `osascript -e 'tell application "System Events" to name of processes'` | ask the user to open it |
| Project saved, frames from 0, scripts may write | `python scripts/gen_jsx.py project P` then `python scripts/run_jsx.py P/scripts/project_check.jsx` | see below |

`project_check` log lines:
- `created ...aep` : the open project was empty, now saved inside P.
- `open project: ...` : user already has a project open; builds go into it. Tell the user which file.
  If that file is outside P, the scripts will not save it: the user saves it themselves after each round.
- `UNSAVED project with N items` : stop. Ask the user to save it or open a new one. Never save their unsaved work under a name they did not choose.
- no log at all : After Effects blocks scripts from writing. Ask the user to turn on
  Settings > Scripting & Expressions > "Allow Scripts to Write Files and Access Network", or an error dialog is open in After Effects.
- `working space: <name>` : note it. If rebuilt frames later look brighter or tinted, this is the first suspect (see pitfalls).

Tool self-test (no After Effects needed): `python scripts/test_tools.py` must print `ALL PASSED`.

## Folders inside the project folder P

`source/` reference video · `frames/` f0000.jpg... · `assets/` cut-out images, plates ·
`check/` frames exported from After Effects and comparison images · `scripts/` SPECs, generated .jsx, logs.

## Getting the video

- The user gives a video file on their computer: copy it into `P/source/`. Never move or change the original.
- The user gives only a link: do not download it. Ask them to save the video themselves, from a
  source they are allowed to save from, and give the file. Say why in one line: video sites set
  their own rules on downloading, so that choice stays with the user.
- Never fetch a video from a site, and never bypass logins, paywalls or bot checks.
- Remind once: the rebuild is for study. Publishing needs the user's own footage, text and brand.

## Permissions

The work runs many shell commands and After Effects scripts. Tell the user up front that they will
see permission prompts and what the commands do (split frames, measure images, run build scripts).
Never click or approve a prompt for them.

## Platform

Written and run on macOS with After Effects 2026. `run_jsx.py` has a Windows path
(`AfterFX.exe -r`) that is untested: say so before relying on it. Override the app with
`AE_APP_NAME` (macOS) or `AE_EXE` (Windows).

## Optional tools

- Speech-to-text with word timestamps (any local Whisper build) for step 2.
- Figma connector for the storyboard. Without it, write the storyboard as Markdown.
