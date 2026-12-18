# Tools for Dusk Lounge

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| HTML and CSS in headless Chrome ([Playwright](https://playwright.dev)) | Gradients, frosted cards with `backdrop-filter`, icons, pills, captions and every word. Picked because type and glass UI are exact in code | Free | Required |
| [Blender](https://www.blender.org) | The frosted 3D card stack on a tray: a model-based 3D object, Blender's job in the top-level `tools.md` | Free (render time) | CSS 3D transforms |
| [OpenArt](https://openart.ai) (or a similar image tool) | Glossy 3D teal icons | Paid, optional | Line icons in a teal circle |
| [Pexels](https://www.pexels.com/videos/) or [Pixabay](https://pixabay.com/videos/) | Stock clips of people at work | Free | Skip them |
| [Manrope](https://fonts.google.com/specimen/Manrope) | Every word | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) speaking the voice-over, for the face share you pick. Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself against a plain wall, or run the graphics full screen with no face |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost and this style uses a lot of face. A few OpenArt icons, Blender render time for the stack, free stock clips. A 12 minute video needs about 1,800 words of voice-over.

## A better tool we don't have yet

A real camera rig or a HeyGen option for two angles in one render would make the two-angle edit truer than cropping. Not available yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`, and for the HTML graphics `npm i playwright` then `npx playwright install chromium`.
3. Install the fonts: Manrope (free, Google Fonts).
