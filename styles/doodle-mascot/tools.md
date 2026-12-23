# Tools for Doodle Mascot

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Mascots, props, the cobalt frame, giant line, boards and every word | HTML canvas in Chrome, or Python with Pillow (kit/doodle.py) | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style (key, pop, done, whoosh, music) | Included | Free (Comes with the style) |
| Product shots (promo and product demo) | Your own light-mode screen recordings | Optional. Without it: explainers and shorts use generic screens drawn in code | Free |
| Detailed prop drawings | OpenArt (Nano Banana 2), ink-line style | Optional. Without it: simpler props drawn in code, as on this page | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Voice-over with word timings | ElevenLabs (voice Bill) | Optional. Without it: your own recording, any text-to-speech, or music only like the original | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |
| Word timings for your own recording | Whisper | Optional. Only needed if your voice-over does not come from ElevenLabs | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screen recordings | Every product moment, inside the cobalt frame | "Real product or website" | Free | Required for promo and product demo. Explainer and social short use generic screens built in code |
| [OpenArt](https://openart.ai) | Detailed prop drawings in ink line style | "Still pictures" | Paid, optional | Props drawn in code as simple outlined shapes |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the mascots, props, prop carousels, headlines, the cobalt frame and the giant typed word (`kit/doodle.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`) and the Inter font.
2. Record your product in light mode at 1920x1080 or larger, typing slowly.
3. Optional: connect OpenArt (props) and ElevenLabs (voice) to Claude Code.
4. Paste the one-line prompt: `Make a Doodle Mascot video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free apart from Claude with code props and no voice. About 140 words of ElevenLabs voice for a 60 second video; a few OpenArt props at about 10 to 45 credits each.
