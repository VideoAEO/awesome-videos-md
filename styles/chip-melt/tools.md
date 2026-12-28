# Tools for Chip Melt

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole job | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Builds and films the 3D scene | Blender, run through Python | Required | Free |
| Films the flat logo and the words | Chrome with Playwright | Required | Free |
| Joining frames and sound | ffmpeg | Required | Free |
| Fonts | Bricolage Grotesque and Hanken Grotesk (Google Fonts), or your own | Required | Free |
| Your logo | An SVG file | Required | Free |

Required: the style can't be made without it. Prices from each tool's own site, 23 Dec 2026.
<!-- glance:end -->

How each tool was chosen is in [`tools.md`](../../tools.md) at the top of the repo.

## Set up

1. Install [Claude Code](https://claude.com/claude-code), [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg` on a Mac) and Python 3 (3.13 for Blender).
2. In a Python 3.13 environment: `pip install bpy scikit-image pillow playwright && playwright install chromium`. The `bpy` package is Blender itself, so you don't install the app.
3. Paste the one-line prompt: `Make a Chip Melt logo intro and outro with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Nothing beyond Claude. The 3D frames take about an hour and a half for both clips on four processor cores with no graphics card. Joining them takes about a minute.
