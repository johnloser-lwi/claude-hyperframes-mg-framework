# Claude HyperFrames MG Framework: how to use it, step by step

This folder makes motion graphics (MGs) in **any** style. It already knows *how to animate*: camera moves, timing,
text reveals and rendering. It does **not** know a *look* yet. You teach it the look by putting reference material
into `references/`. Claude then learns the style, shows you a test, and builds MGs in that style once you approve.

Follow the steps in order. Steps 1-2 happen once per computer. Steps 3-6 happen once per new style. Steps 7-10
happen for every MG.

---

## Step 0. Make a copy for the new style (do this every time)

Keep this folder **empty** as the master. For each new client or style:

1. In Finder, select `Claude HyperFrames MG Framework`, then press **Cmd+D** (Duplicate).
2. Rename the copy `Claude HyperFrames MG Kit (<Client Name>)`, for example `Claude HyperFrames MG Kit (Jane Doe)`.
3. Move the copy into that client's folder, for example `FastFowardVideos/Jane Doe/`.
4. From now on, work **only in the copy**. All the steps below refer to the copy.

> Example of a finished copy: `FastFowardVideos/Greg Harrelson/Claude HyperFrames MG Kit (Greg Harrelson)/`.

---

## Step 1. Check the computer has the tools (once per computer)

Open Terminal and run these three commands one by one:

```bash
node -v
```
It must print `v22` or higher. If it says "command not found", install Node from nodejs.org (LTS).

```bash
ffmpeg -version
```
It must print a version. If not, run `brew install ffmpeg`.

```bash
python3 --version
```
It must print 3.10 or higher.

## Step 2. Let Claude install the rest (once per kit copy)

1. Open the Claude desktop app, go to the **Code** tab, and start a new session with the **kit copy folder** as the
   working folder.
2. Type: **"Set up this kit."**
3. Claude runs `npm install` in `project/`, which installs HyperFrames 0.9.69, the renderer. It also makes a Python
   environment for the style tools. The first render later downloads its own Chrome, which takes about a minute.

---

## Step 3. Collect the reference material

Everything goes into the `references/` folder, inside the subfolder for its kind. The subfolders already exist:

```
references/
  stills/      screenshots of finished MGs in the style        <- REQUIRED (at least 1, ideally 5-15)
  videos/      video clips of finished MGs in the style        <- strongly recommended (for the motion)
  fonts/       the font files the style uses (.ttf / .otf)     <- recommended
  assets/      characters, icons, logos (transparent PNG)      <- if the style uses them
  templates/   Fusion .setting/.comp, AE, Cavalry project files <- optional, best source for exact numbers
  notes.md     anything in words (create this file yourself)   <- optional
```

### 3a. Stills (`references/stills/`): required

These teach Claude the colours, fonts, layout, shadows and how busy the frames are.

**How many:** at least 1; **5-15 is best**. Pick frames that show *different kinds* of MG in the style: a title or
quote card, an icon or list screen, a chart, a character screen, a frame with a strike-through cross. Use the
**finished, settled frame** (after everything has animated in), not a half-faded one.

**How to take them, best quality first:**

- **From DaVinci Resolve (best, full resolution):**
  1. Put the playhead on the frame you want.
  2. Menu **File > Export > Current Frame as Still...**
  3. Choose PNG and save it straight into `references/stills/`.
- **From a video file in QuickTime Player:**
  1. Pause on the frame and press **Cmd+C** (copies the frame).
  2. Open **Preview** and choose **File > New from Clipboard**.
  3. Press **Cmd+S** and save it as PNG into `references/stills/`.
- **Screenshot (when nothing else works, e.g. YouTube or a web page):**
  1. Make the video **full screen** first.
  2. Press **Cmd+Shift+4**, then press **Space**, then click the window. This saves to the Desktop.
  3. Drag the file into `references/stills/`.
  4. Avoid captures with player controls, subtitles or a mouse cursor on top.
- **From a mock-up or design (Figma, Canva, Photoshop):** export it as a PNG at the video size (e.g. 2560x1440).

**Name them** so you can talk about them: `01_quote_card.png`, `02_icon_list.png`, `03_chart.png`...
Claude refers to them by these names.

### 3b. Videos (`references/videos/`): strongly recommended

Stills only show the *look*. Videos let Claude **measure the motion**: how far things slide in, how long they take,
the exact ease, how the camera moves and where it is fastest. Without a video, Claude uses the framework's default
motion, which is good but not that style's own.

**What to give:** 2-5 short clips (5-30 s each) of finished MGs in the style, ideally the same shots your stills came
from.

**How:**
- **From Resolve:**
  1. Set In/Out around the MG.
  2. On the **Deliver** page, choose H.264 or ProRes at the **timeline's full resolution** and **frame rate**.
  3. Set the location to `references/videos/` and render.
- **Original MG render files:** if you have them, just copy them in.
- **Screen recording (last resort):**
  1. Press **Cmd+Shift+5** and choose "Record Selected Portion" around the full-screen video.
  2. Save it into `references/videos/`.
  3. Say in `notes.md` that it is a screen recording, because the timing may be slightly off.

Name them like the stills: `01_quote_card.mp4`, `02_icon_list.mov`...

### 3c. Fonts (`references/fonts/`): recommended

If you know the font, copy its files in:
1. Open **Font Book**, find the font, right-click it and choose **Show in Finder**.
2. Copy the `.ttf` or `.otf` files into `references/fonts/`.
3. Copy **every weight the style uses** (e.g. Bold, Bold Italic, SemiBold), not just one.

If you don't know the font, skip this. Claude will suggest 2-3 close matches for you to choose from, and it never
silently swaps in a different font.

### 3d. Assets (`references/assets/`): if the style has them

- **Characters, people, silhouettes:** transparent PNGs, one pose per file, named by pose:
  `agent_happy.png`, `agent_shrug.png`, `agent_phone.png`.
- **Icons:** transparent PNGs, **all exported at the same canvas size** (e.g. all 512x512), named by meaning:
  `icon_calendar.png`, `icon_phone.png`.
- **Logo:** transparent PNG.
- **Background video or texture** (if the style always sits on one): an MP4/MOV or PNG, named `bg_...`.

White or single-colour silhouettes are ideal: Claude recolours them to the style's colours.

### 3e. Templates (`references/templates/`): optional

If the style was built from templates (Fusion `.setting` or `.comp`, After Effects `.aep`, Cavalry, Motion), copy them
in. Claude reads the exact numbers out of them (ease curves, offsets, sizes) instead of estimating from video.

### 3f. Notes (`references/notes.md`): optional, but helps a lot

Create a text file named `notes.md` in `references/` and write whatever you know, in plain words. For example:

```
- Frame size 2560x1440, 29.97 fps (or 1920x1080 25 fps, etc.)
- Brand colours: gold #fccd56 for highlights, green #3b715e for characters
- Quotes are always white italic, max 3 lines
- Never use pure black
- On the timeline I put a texture layer and a "sauce" glow clip above every MG (don't bake those in)
- Which reference I like most: 03_chart
```

**Always write the frame size and frame rate** of the videos you will be putting the MGs into.

---

## Step 4. Ask Claude to learn the style

1. Open a Claude Code session in the kit copy folder (as in Step 2).
2. Type:

   > **Learn the style in references/.**

3. What Claude does, so you know what to expect:
   1. **Lists what it found** and asks for anything missing (e.g. "no font file; is this Montserrat?").
   2. **Measures the look:** palette, fonts, sizes, shadows, layout.
   3. **Measures the motion** from the videos: entrance ease and distance, text reveal, camera moves.
   4. **Writes the style pack** in `style/`:
      - `style.css`: colours and fonts
      - `style.js`: eases
      - `STYLE.md`: the style sheet in words, with every value naming the reference it came from or marked "guess"
   5. **Builds a style test scene** that copies one of your stills, then shows you a side-by-side image: your
      reference next to its version.

Answer its questions as they come. It may ask a few, such as which font to use, which colour is the highlight, or
whether a texture is baked in or a timeline layer.

## Step 5. Review the style test

Look at the side-by-side and tell Claude what is off, as specifically as you can:

- "The gold is too yellow, use the one in 02_icon_list."
- "Text is too big, about 20% smaller."
- "Shadows are softer and further down-right in the reference."
- "Entrances are slower than that."

Screenshots with red marks help most. Drag the image into the chat and write the note with it. Claude collects your
notes and restates them, and changes nothing until you say **"go ahead"**. Repeat until it matches.

## Step 6. Approve the style

When it looks right, type:

> **The style is approved.**

Claude writes the approval date into `style/STYLE.md`. From now on, every new session in this folder reads that file
and builds in this style. The style is learned; you don't repeat Steps 3-6 for this client.

---

## Step 7. Ask for an MG

For each MG, give Claude four things:

1. **What is said** during the MG (the voice-over line), or the timeline marker and its note.
2. **How long** it is, in seconds or frames, and **when the key words land**. For example, "'coaching' at frame 26,
   'didn't help' at frame 70". Frame 0 is the start of the MG.
3. **What should be on screen:** your idea in a sentence or two, or a rough sketch or screenshot.
4. **A name**, e.g. `quote_coaching`.

Example message:

> Build an MG called quote_coaching, 111 frames. VO: "I've tried coaching before and it didn't help."
> "coaching" lands on frame 26. Shrugging agent on the left, the quote on the right, words rising in.

If your Resolve timeline has the markers and the Resolve connection is on, you can instead say:
"Build the MG for the yellow marker at 01:02:15:10." Claude reads the marker, the length and the words from the
timeline.

## Step 8. What Claude does, and where the file ends up

Claude:
1. Makes a scene folder `project/<name>/` from the starter.
2. Builds it in your style.
3. Checks it automatically.
4. Confirms the camera's fastest moment lands on the right frame.
5. Looks at the frames itself.
6. Renders the final video.

The finished file is **`project/renders/<Name>.mov`**: ProRes 4444, full resolution, with transparency, rendered at
2x and scaled down so text and edges are crisp.

## Step 9. Put it on your timeline

- **Yourself:** import `project/renders/<Name>.mov` into Resolve and place it on a track above the A-roll at the
  marker. Add your usual texture or glow layers above it; those are never baked in.
- **Or let Claude do it** (Resolve open, connection on): say "Place it on the timeline at the marker." It imports
  into its own bin (`Claude MG <project>`), places the clip and names it. It never saves your project.

## Step 10. Give notes and revise

1. Scrub the MG. For each problem, take a screenshot and mark it up in red. Send it with a short note, for example:
   "the camera is too linear here", "start the agent centred", "too far apart".
2. Send notes **one at a time** or all together. Claude restates each one and **doesn't change anything yet**.
3. When you've sent them all, type **"go ahead"**.
4. Claude applies them, re-renders to the **same file name**, and (if asked) swaps the clip on the timeline. Your
   other clips aren't touched.
5. If you say "add X", it **adds** X. It never redoes something you already approved.

Look notes go into `style/STYLE.md`, and general motion lessons go into `docs/ANIMATION_FUNDAMENTALS.md`, so the next
MG starts out better.

---

## Quick reference

| I want to... | Do this |
|---|---|
| Start a new style | Duplicate the empty framework (Step 0), fill `references/` (Step 3), say "Learn the style in references/" |
| Make an MG in a learned style | Open a session in that kit, give name + length + VO timings + idea (Step 7) |
| Find the finished video | `project/renders/<Name>.mov` |
| Change the look everywhere | Tell Claude; it edits `style/` and re-syncs every scene |
| Re-render everything | Say "re-render all scenes" (runs `project/ss_all.sh`) |
| See an example of a trained kit | `Greg Harrelson/Claude HyperFrames MG Kit (Greg Harrelson)/` |

## Folder map

```
README.md        this guide (for you)
CLAUDE.md        instructions Claude reads automatically
references/      YOUR reference material (Step 3)
style/           the learned style (Claude writes it in Step 4)
docs/            the rulebooks Claude follows (animation fundamentals, style learning, technical, review)
engine/          the animation code shared by every style (don't edit by hand)
tools/           measuring scripts Claude uses (colours, character sizes, motion tracking)
project/         where scenes are built; project/renders/ holds the finished .mov files
```

## If something goes wrong

- **"command not found: node / ffmpeg"**: redo Step 1.
- **The first render is slow:** it is downloading its own Chrome, once. Later renders take about 15-60 s each.
- **Wrong font in the render:** the font file isn't in `references/fonts/`. Add it and tell Claude.
- **Video looks jagged:** you're looking at a draft render. The final is always the `.mov` in `project/renders/`.
- **Claude builds in a grey placeholder look:** no style has been learned in this copy yet. Do Steps 3-6.
