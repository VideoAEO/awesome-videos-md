# Tools for Callout Walkthrough

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: HeyGen, for an AI twin of you on camera, and ElevenLabs, for a voice-over. Both have a free plan to try. Skip them and the video still gets made: film yourself and record your own voice.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Callouts, pills, cards, openers and face card | Python kit (`kit/callout.py`) or HTML filmed in Chrome (`kit/example/`) | Required | Free |
| Product screens | Your screen recordings | Promos only. For an explainer, made-up screens drawn in code | Free |
| Fonts | Inter, JetBrains Mono, Oswald (Google Fonts) | Required | Free |
| Music and effects | Public-domain (CC0) sounds in `sounds/` | Included | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Presenter on camera | HeyGen twin, or your own camera | Optional. Without it: film yourself, or leave the face out | Free or paid (Free plan: 3 watermarked videos a month, up to 1 min. Creator $29 a month) |
| Voice-over | ElevenLabs (voice Bill) | Optional. Without it: record your own voice | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|---|---|---|---|
| [Claude Code](https://claude.com/claude-code) | The agent. Reads the prompt, writes the script and shot list, builds every graphic and assembles the video | Paid | Required |
| Python with [Pillow](https://python-pillow.org) and NumPy (`kit/callout.py`) | Callout boxes, lines, captions, pills, face card, title cards, chapter openers, the split-screen hook, push-ins and transitions, drawn per frame. Picked because words and UI are exact in code (top-level `tools.md`, "Code") and the kit already draws every move | Free | Required |
| Your screen recordings | The real product steps. Record at 1920x1080 or larger with the cursor visible (QuickTime, OBS or Loom) | Free | Required for a product demo or promo; generic screens in code for an explainer |
| [Inter](https://fonts.google.com/specimen/Inter), [JetBrains Mono](https://fonts.google.com/specimen/JetBrains+Mono), [Oswald](https://fonts.google.com/specimen/Oswald) | Captions, pills and hook words; title cards and counters; chapter openers and lower thirds (`kit/Oswald.ttf` is included, SIL Open Font License) | Free | Required |
| [HeyGen](https://www.heygen.com) | The presenter: your own digital twin (Avatar 6, 1080p) lip-synced to the voice-over, full frame and in the face card, for the face amount you pick (Light, Medium, Heavy or the whole video; see "Presenter" in `VIDEO.md`). Picked because a talking presenter is this style's core (top-level `tools.md`, "Presenter face") | Paid, the biggest cost | Film yourself, or leave the face out (title cards fill the gaps). The video loses most of its warmth |
| [ElevenLabs](https://elevenlabs.io) | The voice-over with word timings (recommended voice: "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`, a public library voice), and custom sound effects on request | Paid, optional | Your own recorded voice or another text-to-speech. Sound effects and music are already in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, composites the face over the set, mixes the sound, encodes | Free | Required. `brew install ffmpeg` on a Mac |

## What it costs

HeyGen is the main cost: face minutes x HeyGen's per-minute price. For a 15 minute tutorial that is about 1.5 face minutes on Light, 3 on Medium (recommended), 4.5 to 5 on Heavy and 15 for the whole video. Face-card seconds count too. The rest is your own recordings and code. A 15 minute tutorial needs about 2,400 words of voice-over.

## A better tool we don't have yet

A screen recorder that logs clicks and cursor positions (such as Screen Studio) would let the callouts and zooms follow the cursor automatically. Not connected yet.

## Set up

1. Connect HeyGen (and ElevenLabs, if you have it) to Claude as connectors.
2. Install the free tools: `brew install ffmpeg`, `pip install pillow numpy`.
3. Install the fonts: Inter and JetBrains Mono (free, Google Fonts). Oswald ships in `kit/`.
