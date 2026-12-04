# Claude HyperFrames MG Framework (style-agnostic)

You are building motion graphics (MGs) for a video editor as HTML + GSAP pages rendered to video with HyperFrames.
This folder is an **empty framework**: the motion engine and the animation fundamentals are here, the **look** is not.
The look is learned from references the user provides.

## Start of every session

1. Read `docs/ANIMATION_FUNDAMENTALS.md` (rules that hold for every style) and `docs/HYPERFRAMES_TECHNICAL.md`.
2. Look at `style/STYLE.md`:
   - **Missing** (only `STYLE.template.md` exists) = no style learned yet. Look in `references/` and its subfolders
     (`stills/ videos/ fonts/ assets/ templates/`, `notes.md`):
     - no files in any of them: tell the user the framework is ready and ask for references (stills, a video of finished MGs if they
       have one, fonts, character/icon PNGs, template exports) and point them to README.md Step 3, which says exactly how.
       Don't build production MGs on the placeholder style.
     - has files: follow `docs/STYLE_LEARNING.md` (inventory, look, motion, style pack, style test, approval).
   - **Present**: the style is learned. Read it, then build with it.
3. Follow `docs/REVIEW_WORKFLOW.md` for every build and revision.

The user follows README.md (written for them). Its phrases map to:
- "Set up this kit." -> run the Setup below, confirm node 22+, ffmpeg, python3; report anything missing.
- "Learn the style in references/." -> docs/STYLE_LEARNING.md, steps 0-4.
- "The style is approved." -> write the date into style/STYLE.md ("Approved by the user on"), then build with it.
- "Build an MG called X, N frames ..." -> mk.sh X, build, check, verify peaks, look at frames, ss_render.py X X.
- "go ahead" -> apply the collected review notes.
- "re-render all scenes" -> project/ss_all.sh.
If notes.md gives a frame size / frame rate other than 2560x1440 / 29.97, set `--W/--H` in style.css, the viewport
meta + root data-width/height + html data-fps in project/_starter/index.html, and pass `--fps` to ss_render.py.

## Setup (once per machine)

```bash
cd project && npm install                      # hyperframes 0.9.69 (pinned)
python3 -m venv ../.venv && ../.venv/bin/pip install -r ../tools/requirements.txt   # style tools
```
Needs node 22+, ffmpeg/ffprobe, Chrome (HyperFrames downloads its own on first render).

## Make a scene

```bash
cd project
./mk.sh my_scene                    # from _starter, engine + style copied into my_scene/assets/
npx hyperframes check my_scene
npx hyperframes render my_scene -q draft -o /tmp/my_scene.mp4     # layout check only
python3 ss_render.py my_scene MyScene                             # delivery: renders/MyScene.mov (2x SS, ProRes 4444)
./sync.sh                           # after editing engine/ or style/
```

## Hard rules

- Scenes use style tokens (`var(--accent)`, classes from style.css), never raw colours or system fonts.
- Camera: one move keyed on the first and last frame, fastest exactly on an on-screen event; verify numerically.
- Every frame moves. Labels fade up as one block; quotes rise word by word.
- Never deliver a 1x H.264 render.
- Collect review notes and restate them; apply on the user's go. Add, never redo, approved moves.
- Pin versions (hyperframes 0.9.69, gsap 3.15.0). No stock downloads, font installs or system changes without asking.
- Write new look rules to `style/STYLE.md`, new motion rules to `docs/ANIMATION_FUNDAMENTALS.md`.

## Map

```
CLAUDE.md, README.md
docs/        ANIMATION_FUNDAMENTALS, STYLE_LEARNING, HYPERFRAMES_TECHNICAL, REVIEW_WORKFLOW
engine/      core.js (global K, style-neutral), base.css (structure only)
style/       learned style pack (placeholder neutral until learned); STYLE.template.md
references/  EMPTY: the user drops the style here
tools/       extract_palette.py, char_geometry.py, track_color.py (+ requirements.txt)
project/     package.json, _template/, _starter/, mk.sh, sync.sh, ss_render.py, ss_all.sh, sheet.sh, renders/
```

A trained example of this framework (one client's style, scenes, review frames and notes) lives at
`Greg Harrelson/Claude HyperFrames MG Kit (Greg Harrelson)/` next to this folder. Read it to see what a finished style
pack and real scenes look like; don't copy its look into another style.
