# Tools for Ivory Player

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: HeyGen or OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| The player, scrub bar, cards, title card, comments, charts and the close | HTML canvas in Chrome, or Python with Pillow and NumPy (kit/player.py) | Required | Free |
| The low map glide | Drawn in code as a 2.5D scene, as in our film; Blender for a true 3D city | Required. (code) | Free |
| Fonts | Source Serif 4, Inter and JetBrains Mono (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style (click, paper, whoosh, pop, a lo-fi track) | Included. ElevenLabs can make custom ones | Free (Comes with the style) |
| The presenter | Your own talking-head recording | Promos only. Without it: an avatar can stand in | Free |
| A presenter without filming | HeyGen avatar, or OpenArt (an image of a made-up person, then image-to-video, as in our film) | Optional. Without it: record yourself on a phone against a plain wall | Free or paid (HeyGen: Free plan: 3 watermarked videos a month, up to 1 minute each. $29 a month (Creator) to remove the watermark. OpenArt: Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Product screens | Your own screen recordings, light mode | Optional. Without it: explainers can use charts drawn in code | Free |
| Voice-over | Your own voice, or ElevenLabs (voice Bill) | Optional. Without it: your own recording | Free or paid (Free if you use your own. Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. HeyGen is optional when you record yourself.

| Tool | What it does here | Why this tool (see ../../tools.md) | Free or paid | Without it |
|------|-------------------|------------------------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, draws and renders every frame | Does every step end to end and checks its own frames | Paid | Required |
| Your own talking-head and screen recordings | The presenter and product inside the player | "Real product or website"; a real person on camera builds trust | Free | Required for promo; HeyGen can stand in for the face |
| [HeyGen](https://www.heygen.com) | The presenter as an avatar, Avatar 6 at 1080p | "Presenter": the best avatar quality available | Paid, optional | Record yourself on a phone against a plain wall |
| [Blender](https://www.blender.org) | The low 3D map or model scene | "Model-based 3D": an exact camera path over one scene | Free | A 2.5D tilt of a flat map in code |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | "Voice": the style's named voice, with timings | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [Whisper](https://github.com/openai/whisper) | Word timings when the voice did not come from ElevenLabs | "Word timings" | Free | Only needed for your own recording. `pip install openai-whisper` |
| [ffmpeg](https://ffmpeg.org) | Encodes the video and mixes the sound | "Assembly" | Free | Required. `brew install ffmpeg` on a Mac |
| Python 3 with Pillow and NumPy | Draws the ivory page, the player frame and playhead, side cards, title cards, comments and charts (`kit/player.py`) | "Words on screen" and "Motion graphics": code keeps every word and edge exact | Free | Required. `pip install pillow numpy` |
| [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) font | Serif titles, values and the closing line | Closest free match to the look | Free | Liberation Serif or any classic serif |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every sans word on screen | Clean free sans close to the look | Free | Required |

## Set up

1. Install Claude Code, ffmpeg, Python 3 (`pip install pillow numpy`), Inter and Source Serif 4.
2. Record yourself talking to camera (1080p, eye level, plain wall) and your product in light mode at 1920x1080.
3. Optional: install Blender; connect HeyGen and ElevenLabs to Claude Code.
4. Paste the one-line prompt: `Make an Ivory Player video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Free with your own recordings, apart from Claude. With HeyGen, the face is the main cost (about 20 percent face share keeps it down); about 150 words of ElevenLabs voice for parts without the presenter.
