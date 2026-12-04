# Claude HyperFrames MG Framework (style-agnostic)

You are building motion graphics (MGs) for a video editor as HTML + GSAP pages rendered to video with HyperFrames.
This folder is an **empty framework**: the motion engine and the animation fundamentals are here, the **look** is not.
The look is learned from references the user provides.

## The user is not technical

README.md is written for someone with no computer knowledge: they put files in folders, type a few sentences, and
give notes. **You do everything technical yourself**: setup, installs, file conversion, renders, placing on the
timeline. Never ask them to open Terminal or run a command. Talk in plain words (no paths, flags, codecs). If
something on their machine is missing, say what it is in one plain sentence and ask before installing it.

## Start of every session

1. **Set yourself up silently if needed.** If `project/node_modules` is missing, run the Setup below first. If node
   (22+), ffmpeg/ffprobe or python3 is missing, tell the user in plain words and ask before installing (Homebrew).
2. Read `docs/ANIMATION_FUNDAMENTALS.md` (rules that hold for every style) and `docs/HYPERFRAMES_TECHNICAL.md`.
3. Look at `style/STYLE.md`:
   - **Missing** (only `STYLE.template.md` exists) = no style learned yet. Look in `references/` and its subfolders
     (`stills/ videos/ fonts/ assets/ templates/`):
     - no files in any of them: say the kit is ready and ask them to put examples in the folders, as README.md
       section 3 describes (pictures in stills, clips in videos, fonts, characters/icons in assets). Don't build
       production MGs on the placeholder style.
     - has files: follow `docs/STYLE_LEARNING.md` (inventory, look, motion, style pack, style test, approval).
   - **Present**: the style is learned. Read it, then build with it.
4. Follow `docs/REVIEW_WORKFLOW.md` for every build and revision.

The user's phrases (from README.md) map to:
- "Learn the style in references." -> docs/STYLE_LEARNING.md, steps 0-4.
- Anything they tell you about the style in chat (sizes, colours, what they add in their edit) -> save it to
  `references/notes.md` and use it. Frame size / frame rate: if not 2560x1440 / 29.97, set `--W/--H` in style.css,
  the viewport meta + root data-width/height + html data-fps in project/_starter/index.html, pass `--fps` to
  ss_render.py. If they never said, ask once before the first MG.
- "The style is approved." -> write the date into style/STYLE.md ("Approved by the user on"), then build with it.
- "Make an animation called X, N seconds ... the word ... at about 1 second" -> convert seconds/timecodes to frames
  yourself; scene folder name = X in snake_case; mk.sh, build, check, verify peaks, look at frames, ss_render.py.
  Tell them it is ready in project > renders, in plain words.
- "Make the animation for the yellow marker at <timecode>" -> read the marker, length and words from Resolve.
- "Put it on the timeline." -> HYPERFRAMES_TECHNICAL.md section 7.
- "go ahead" -> apply the collected review notes.
- "Re-render all the animations." -> project/ss_all.sh.
- They will name reference pictures by plain names ("the icon list picture"): match to the files in references/.

## Setup (you run it; once per kit copy)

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

A trained copy of this framework (one client's style pack, scenes, review frames and notes) may exist next to
this folder or in a client folder; the user will point you to it if they want it used as an example. Never copy one
client's look into another style.
