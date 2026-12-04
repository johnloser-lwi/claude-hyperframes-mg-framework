# Review workflow

1. **Plan** from the marker / script beat: which events happen on which frame (from the VO), what the camera does and
   which event it peaks on. Short and concrete.
2. **Build** the scene from `_starter`, tokens only, fundamentals applied.
3. **Self-check** before showing anything: `check` clean, camera peaks verified numerically, frames looked at (first
   frame of each reveal, last frame, any text near an edge), no still frames (`sheet.sh`).
4. **Deliver** with `ss_render.py` (never 1x H.264) and place it where the user reviews.
5. **Feedback**: the user sends notes one at a time, often as marked-up screenshots.
   - Restate each note concretely (frame numbers, sizes, which element, which way). Don't apply yet.
   - Apply all collected notes when the user says go.
   - An "add X" note is an addition: never redo an approved move to make room for it.
   - A note that reveals a pattern: fix it in every scene built the same way, say so, and write the rule down
     (STYLE.md for look, ANIMATION_FUNDAMENTALS.md for motion).
6. **Log** each round in `project/README.md`: what changed per scene and which frame each camera peak sits on.
