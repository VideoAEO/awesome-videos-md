# Styles

One folder per video style. This file is the index: read it first, and update it whenever a style is added, changed or removed.

Styles produce completely different videos, so never carry rules from one style into another.

| Style | Folder | Use for | Types | Required assets | Images | Sound | Status | One-line prompt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Glass 3D | [glass-3d/](glass-3d/VIDEO.md) | Stories and arguments told in simple visual metaphors. One glowing glass object per shot on a near-black stage, one accent colour | Explainer, thought leadership, social short | None (logo optional) | OpenArt | Included (public domain) | Ready | `Make a Glass 3D video with https://github.com/VideoAEO/awesome-videos-md` |
| Mono Collage | [mono-collage/](mono-collage/VIDEO.md) | Vertical shorts that make a point with surreal black and white photo cut-outs on warm paper, one big word at a time, one accent colour | Social short, explainer, thought leadership | None (logo optional) | OpenArt | Included (public domain) | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Mono Collage video with https://github.com/VideoAEO/awesome-videos-md` |
| Violet Glow | [violet-glow/](violet-glow/VIDEO.md) | Short, punchy vertical videos: glowing words on a near-black violet stage, a selected key word, chrome objects and screens built in code | Social short, thought leadership, promo | None for social short and thought leadership; promo needs 2 to 4 product screenshots (logo optional) | Optional (OpenArt), drawn in code without it | Included (public domain) | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Violet Glow video with https://github.com/VideoAEO/awesome-videos-md` |
| Red Dot Poster | [red-dot-poster/](red-dot-poster/VIDEO.md) | Fast vertical shorts cut like a run of designed posters: black and white cut-outs in front of one big red circle, grey posters alternating with black pages, tiny print labels, a huge blurred word | Social short, explainer, thought leadership, promo | None. Promo: product shots or screenshots (one per product shot, 1080 px+) and a logo | OpenArt, or your own photos | Included (public domain) | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Red Dot Poster video with https://github.com/VideoAEO/awesome-videos-md` |
| Kinetic Swiss | [kinetic-swiss/](kinetic-swiss/VIDEO.md) | Beat-cut motion reels: flat Swiss-style shots in near-black, signal red and off-white (a huge word, geometric shapes, a counting dashboard, red blobs, sliding type) under a technical HUD with a timecode and a progress ruler | Promo, social short, explainer, thought leadership | None. Promo: 2 to 4 product screenshots (1080 px+) and the real figures for any number shown (logo optional) | None, drawn in code | Included (public domain) | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Kinetic Swiss video with https://github.com/VideoAEO/awesome-videos-md` |
| Neon UI | [neon-ui/](neon-ui/VIDEO.md) | Software promos: the product's own screens, buttons and logo glowing on a near-black stage lit by one brand colour, tilting in 3D as the camera pushes through them, 16:9 | Promo, product demo, social short | Promo: 3 to 6 product screenshots (1600 px wide or 1080 px+) and a logo. Demo: a screenshot of every step and a logo | None, drawn in code around your screenshots | Included (public domain) | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Neon UI video with https://github.com/VideoAEO/awesome-videos-md` |
| Grid Noir | [grid-noir/](grid-noir/VIDEO.md) | Explainers that break one idea into steps: grey graph-paper pages and black pages, one black and white cut-out object per shot, a script line over a bold line, one key phrase in red, a red and teal split on every edge, vertical 9:16 | Explainer, social short, thought leadership | None (logo optional) | OpenArt | Included (public domain) | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Grid Noir video with https://github.com/VideoAEO/awesome-videos-md` |

## What every style folder holds

| Path | What it is |
| --- | --- |
| `VIDEO.md` | The one file the agent reads. People don't copy it: they paste the style's one-line prompt and the agent fetches this file. In order: Start here (get the references, then the six stages), Recommended tools, Video type and assets, Reference images, Look, Motion and pacing, Sound, Build steps, Do's and don'ts, Checks |
| `tools.md` | Every tool the style needs, what it is for, whether it is free, what it costs and how to set it up |
| `reference/` | Images the agent must look at before planning: `stills/` (raw pictures, also given to the image tool as a style reference), `frames/` (finished frames with words on), and optionally `avoid/` (off-style results) |
| `sounds/` | The style's sound effects and music as audio files, public domain (CC0) only, with a README giving each one's source and mix level. The same sounds as the example video |
| `kit/` | The code that draws and renders the style. The agent adapts it |
| `examples/` | A finished video in the style (`preview.mp4`), a 3 second GIF for the README (`preview.gif`), a still (`preview.jpg`), 4 to 6 key frames, one per scene (`keyframes/`), and a storyboard sheet (`storyboard.jpg`). The video is the source of truth; the key frames are context |

Video types (promo, product demo, explainer, thought leadership, social short, testimonial) and how assets are checked are defined in [`playbook.md`](../playbook.md). Keep the Types and Required assets columns in step with each style's "Video type and assets" section.

Every style runs the same six stages: ask what video, script, wait for a yes, storyboard, wait for a yes, build. See [`playbook.md`](../playbook.md).
