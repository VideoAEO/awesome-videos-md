# Examples

A 10.8 second example made with this style's prompt, in the general vibe: a made-up project app called "Taskmoss" (not a real product), no voice, music and four quiet sound effects.

| File | What it is |
|------|------------|
| `preview.mp4` | The example, 1920x1080, 30 fps, 10.8 s, mixed to -14 LUFS |
| `preview.gif` | 3 seconds of the signature move (the push in to white on a task row), 480 px wide |
| `preview.jpg` | One frame of the push-in |
| `storyboard.jpg` | The storyboard sheet it was built from |
| `keyframes/` | One frame per scene, in order (below) |

## Key frames

| File | Time | Scene |
|------|------|-------|
| `keyframes/01.jpg` | 1.4 s | Type card: "Forty tasks. One launch date." |
| `keyframes/02.jpg` | 3.3 s | Signature move: pushed in until one task row fills the frame, a box ticked |
| `keyframes/03.jpg` | 5.9 s | Status pill: "On track" |
| `keyframes/04.jpg` | 7.3 s | Board view on the warm wallpaper, a card dragged into Done |
| `keyframes/05.jpg` | 8.8 s | Type card: "Plans that keep up." |
| `keyframes/06.jpg` | 10.5 s | End card: logo mark and name |

## How it was made

Script (on-screen words only): "Forty tasks. One launch date." / the task list / "Shifting 3 dates..." then "On track" / the board / "Plans that keep up." / the name. The two wallpapers come from OpenArt (Nano Banana 2, prompts in `../VIDEO.md`); everything else is drawn in code with `../kit/`. Sounds are the style's own set in `../sounds/`.
