# Tools for Bounce Tiles

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| The agent | Claude (Claude Code, on the strongest model you have) | Runs the whole six-stage flow (see "Claude (Claude Code)") | Paid (Claude plan) | Required |
| Tiles, ball and every 3D scene | Blender (free): a tile grid, an exact bouncing ball path, tiles lifting on contact, a camera that follows. The style is model-based 3D: the same tiles and ball in every shot on exact camera paths | Model-based 3D: the same tiles and ball in every shot on exact camera paths (see "Blender") | Free | A 2.5D version in code from `kit/tiles.py` (isometric tiles drawn in Python, lifting on contact). Flatter, no real depth of field, still reads |
| Words | Code: HTML and CSS in headless Chrome, or Pillow, composited over the render | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Required, free |
| Sound effects | The set in `sounds/`: tap, clack, whoosh, rise, chime. Included, free to use | Public domain sounds ship with the style, so the video has sound with no extra tool (see "Sound libraries") | Free | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Public domain sounds ship with the style, so the video has sound with no extra tool (see "Sound libraries") | Free | Already included |
| Voice | ElevenLabs, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | The style's named library voice with word timings (see "ElevenLabs") | Paid (free tier) | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Free |

## Set up

1. **Claude Code.** Install it and sign in. Paste the one-line prompt.
2. **ffmpeg and Python.** Install ffmpeg and Python 3 with Pillow and NumPy (`pip install pillow numpy`). For HTML shots, install Playwright (`pip install playwright && playwright install chromium`).
3. **Fonts.** Download the free fonts named under "Look" in `VIDEO.md` from Google Fonts and install them.
4. **Blender (recommended).** Install Blender (free, blender.org). Claude drives it from the command line with a Python script (`blender -b -P scene.py`). Without it, `kit/tiles.py` draws a 2.5D version.
5. **ElevenLabs (optional).** Connect it for the Bill voice and custom sounds. Without it, record the voice yourself or skip it.
