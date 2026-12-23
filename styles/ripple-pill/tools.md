# Tools for Ripple Pill

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Words, pill, rings, chips, lines, cursor and camera | Code: HTML, CSS and JavaScript in Chrome | Required | Free |
| Font | Manrope (Google Fonts) | Required | Free |
| Putting it together | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom sounds | Free (Comes with the style) |
| Your logo | Your own wordmark | Promos only | Free |
| Product panels | Your screenshots, redrawn as clean glass panels in HTML and CSS | Optional. Without it: a plain list panel drawn in code (explainers and social shorts) | Free |
| Voice-over | ElevenLabs, voice "Bill" | Optional. Without it: record it yourself or leave it out | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| The agent | Claude (Claude Code, on the strongest model you have) | Runs the whole six-stage flow (see "Claude (Claude Code)") | Paid (Claude plan) | Required |
| Everything on screen | Code: HTML, CSS and JavaScript in headless Chrome (Playwright or Puppeteer), rendered frame by frame: words, grid, ripples, counter, chips, lines, panels, cursor. Start from `kit/ripple.py` for the ripple pill | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Required, free |
| Product panel | My screenshot, redrawn as a clean light panel in HTML and CSS with CSS 3D tilt | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | A generic panel in code for general vibe |
| Sound effects | The set in `sounds/`: pop, type, whoosh, click, tick. Included, free to use | Public domain sounds ship with the style, so the video has sound with no extra tool (see "Sound libraries") | Free | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Public domain sounds ship with the style, so the video has sound with no extra tool (see "Sound libraries") | Free | Already included |
| Voice | ElevenLabs, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | The style's named library voice with word timings (see "ElevenLabs") | Paid (free tier) | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Free |

## Set up

1. **Claude Code.** Install it and sign in. Paste the one-line prompt.
2. **ffmpeg and Python.** Install ffmpeg and Python 3 with Pillow and NumPy (`pip install pillow numpy`). For HTML shots, install Playwright (`pip install playwright && playwright install chromium`).
3. **Fonts.** Download the free fonts named under "Look" in `VIDEO.md` from Google Fonts and install them.
4. **ElevenLabs (optional).** Connect it for the Bill voice and custom sounds. Without it, record the voice yourself or skip it.
