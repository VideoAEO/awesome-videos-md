# Tools for Frosted Icon

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: Code (gradients and a blurred copy behind a tinted pocket), or OpenArt for a richer glass edge and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Words, cursor, camera and window | Code: HTML and CSS in Chrome | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Putting it together | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included. ElevenLabs can make custom sounds | Free (Comes with the style) |
| Your logo | Your own wordmark | Promos only | Free |
| Frosted glass icon | Code (gradients and a blurred copy behind a tinted pocket), or OpenArt for a richer glass edge | Optional. Without it: drawn in code, as on this page | Free or paid (Free, or paid credits) |
| Product in the window | Your own screenshot | Optional. Without it: a plain white panel drawn in code (explainers and social shorts) | Free |
| Voice-over | ElevenLabs, voice "Bill" | Optional. Without it: most teasers have no voice | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| The agent | Claude (Claude Code, on the strongest model you have) | Runs the whole six-stage flow (see "Claude (Claude Code)") | Paid (Claude plan) | Required |
| Every word, number, card and UI piece | Code: HTML and CSS in headless Chrome (Playwright or Puppeteer), or Python with Pillow | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Required, free |
| Frosted glass 3D icon | OpenArt (or a similar image generator): one frosted glass icon on white (a folder, a document, a speech bubble), then cut out | Image models give the richest finish for this kind of picture (see "OpenArt: image models") | Paid (credits) | A glass card drawn in code (CSS backdrop blur, white highlight, soft shadow). Flatter: the video loses the thick refracting glass edge |
| Icon motion | Code: the cut-out icon floats and tilts slightly with CSS 3D, plus a light sweep | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Free |
| Product panel | My product screenshot or a generic panel built in code | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Free |
| Sound effects | The set in `sounds/`: pop, click, whoosh, shimmer. Included, free to use | Public domain sounds ship with the style, so the video has sound with no extra tool (see "Sound libraries") | Free | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Public domain sounds ship with the style, so the video has sound with no extra tool (see "Sound libraries") | Free | Already included |
| Voice | ElevenLabs, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | The style's named library voice with word timings (see "ElevenLabs") | Paid (free tier) | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Exact, sharp and repeatable for words, shapes and motion graphics (see "Code" and "Blender") | Free | Free |

## Set up

1. **Claude Code.** Install it and sign in. Paste the one-line prompt.
2. **ffmpeg and Python.** Install ffmpeg and Python 3 with Pillow and NumPy (`pip install pillow numpy`). For HTML shots, install Playwright (`pip install playwright && playwright install chromium`).
3. **Fonts.** Download the free fonts named under "Look" in `VIDEO.md` from Google Fonts and install them.
4. **OpenArt (optional).** Connect the OpenArt connector in Claude. Without it the free fallback in the table is used.
5. **ElevenLabs (optional).** Connect it for the Bill voice and custom sounds. Without it, record the voice yourself or skip it.
