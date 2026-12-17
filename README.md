<div align="center">

# Awesome VIDEO.md

**Copy a prompt. Get a video in that style.**

A collection of `VIDEO.md` files. Each one is a prompt that tells an AI coding agent how to build a whole video in one editing style.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Styles](https://img.shields.io/badge/styles-0-0b5cff)
![License](https://img.shields.io/badge/license-MIT-2f2a28)

[Browse the styles](https://videoaeo.com/video-prompts/) · [Add a style](CONTRIBUTING.md) · [Request a style](../../issues/new/choose)

</div>

> **Status:** this repo is being set up. The structure is in place. The first styles are on the way.

## What is VIDEO.md?

`VIDEO.md` is a plain markdown file that describes one video editing style: how it looks, how it moves, how it sounds and how to build it.

Paste it into Claude Code (or Codex, or Cursor) with your blog post, and the agent builds the video and hands you an MP4. No editing software and no timeline.

| File | Who reads it | What it defines |
|------|--------------|-----------------|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How a page should look |
| `VIDEO.md` | Video agents | How a video should look, move and sound |

## How to use

1. Pick a style from the [collection](#collection).
2. Install the tools listed in that style's `tools.md`.
3. Copy the style's `VIDEO.md` into your agent, fill in the blanks at the top (your post, colours, fonts, logo), and run it.

## Collection

Styles are grouped by the kind of video they make.

### Explainer

_Coming soon._

### Presenter

_Coming soon._

### Data

_Coming soon._

### Shorts

_Coming soon._

<!-- Entry format:
- [**Style name**](styles/style-name/) - One line on the look. Tools: Claude Code, HyperFrames, ffmpeg.
-->

## What's inside each style

Every style is one folder in [`styles/`](styles/):

| File | Purpose |
|------|---------|
| `VIDEO.md` | The prompt. What the agent reads. |
| `tools.md` | Every tool the style needs, what it is for, whether it is free, and how to set it up. |
| `preview.mp4` | A real video made with this prompt. |
| `preview.jpg` | A still for the README and the website. |

Every `VIDEO.md` has the same sections:

| # | Section | What it captures |
|---|---------|------------------|
| 1 | Your inputs | The blanks to fill in: source post, brand colours, fonts, logo |
| 2 | Look | Layouts, colour roles, type rules |
| 3 | Motion and pacing | How things enter and leave, how long scenes hold, when to cut |
| 4 | Sound | Voice, music and sound effect rules |
| 5 | Build steps | What the agent runs, in order, to get an MP4 |
| 6 | Do's and don'ts | Guardrails for this style |
| 7 | Checks | What to verify before calling the video done |

## What the prompts don't do

A prompt handles the edit. It doesn't choose the topic, research what people search for, write a script people finish, review the cut or publish it. [VideoAEO](https://videoaeo.com) does those parts as a service.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: copy [`styles/_template/`](styles/_template/), write your prompt, make a real video with it, and open a pull request.

## License

[MIT](LICENSE)
