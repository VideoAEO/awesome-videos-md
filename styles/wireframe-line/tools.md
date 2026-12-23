# Tools for Wireframe Line

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Every line, panel, gradient tile and camera glide | Python with Pillow and NumPy (kit/wire.py), or HTML canvas in Chrome | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style (draw, blip, glow, whoosh, music) | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| Your product traced into wireframes (promo and demo) | Your own screenshots, redrawn as lines, never shown | Optional. Without it: not needed for an explainer: generic wireframes stand in | Free |
| Voice-over with word timings | ElevenLabs (voice Bill) | Optional. Without it: your own recording or any text-to-speech, or no voice at all like the original | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |
| Word timings for your own recording | Whisper | Optional. Only needed if your voice-over does not come from ElevenLabs | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. No image tool: line work in code gives the sharpest result for this look.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screenshots | Traced into line wireframes for promo and demo | "Real product or website": the real layout, simplified | Free | Required for promo and product demo only |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws every line, shape, gradient tile and label, and the camera moves (`kit/wire.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`) and the Inter font.
2. Optional: connect ElevenLabs to Claude Code for the voice (or run it with music only).
3. Paste the one-line prompt: `Make a Wireframe Line video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free apart from Claude, plus about 100 words of ElevenLabs voice for a 60 second video if you want a voice.
