# Tools for Icon Deck

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extra: ElevenLabs, for a voice-over. It has a free plan to try. Skip it and the video still gets made.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Extruded tiles, stages, tablet, rings and every word | Code that Claude writes: 3D web pages rendered frame by frame in Chrome, as on this page, or the Python drawing kit that ships with the style | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included | Free (Comes with the style) |
| Product screens inside the tablet | Your own screen recordings or screenshots | Promos only. Without it: an explainer can use simple screens built in code | Free |
| Tiles with true depth and studio light | Blender (one tile model, a glyph per tile) | Optional. Without it: the code tiles above: a little less depth on fast turns | Free |
| Font | Plus Jakarta Sans (Google Fonts) | Optional. Without it: inter or Poppins | Free |
| Voice-over with word timings | ElevenLabs (the style file names one voice) | Optional. Without it: your own recording; Whisper for timings | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. Blender gives the best tiles and is free; ElevenLabs gives the best voice and has a free fallback.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own screen recordings or screenshots | Every tablet scene | "Real product or website": real screens beat any drawn copy, and recordings give real clicks for free | Free | Required for promo and product demo. Explainer and social short use generic screens built in code (general vibe) |
| [Blender](https://www.blender.org) | The extruded icon tiles: one model, a glyph per tile, true flips, fans and rings | "Model-based 3D": one object that must stay identical in every shot, on exact camera paths | Free | `kit/tiles.py` `tile()`: a code tile with a fake edge and shadow. Flatter flips |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the plum and blush stages, code tiles, the tablet frame, headlines and camera moves on every frame (`kit/tiles.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`) and the Inter font.
2. Optional: install Blender (free) for the tiles, and connect ElevenLabs to Claude Code for the voice.
3. Record each feature of your product in light mode at 1920x1080 or larger, one short clip per feature, with the cursor moving slowly and clicking clearly.
4. Paste the one-line prompt: `Make a Icon Deck video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

With Blender, code tiles and your own recordings everything is free apart from Claude and the voice. A 60 second promo needs about 140 words of ElevenLabs voice.
