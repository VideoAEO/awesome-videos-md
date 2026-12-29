# Tools for Engraved Metal

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole job | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Draws the intro | Headless Chrome with Playwright | Required | Free |
| Draws the outro | Blender, run through Python | Required | Free |
| Adds the background, the flat logo and the words | Chrome with Playwright | Required | Free |
| Joining frames and sound | ffmpeg | Required | Free |
| Fonts | Bricolage Grotesque and Hanken Grotesk (Google Fonts), or your own | Required | Free |
| The speaker | A clip you film, or one of your own avatar | Required | Free if you film it |
| Your logo | An SVG file | Required | Free |

Required: the style can't be made without it. Prices from each tool's own site, 23 Dec 2026.
<!-- glance:end -->

How each tool was chosen is in [`tools.md`](../../tools.md) at the top of the repo.

## Set up

1. Install [Claude Code](https://claude.com/claude-code), [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg` on a Mac) and Python 3 (3.13 for Blender).
2. Make two Python environments. One for Blender, with Python 3.13: `pip install bpy shapely svgelements` (bpy is Blender for Python, free). It runs `shapes.py` and `plate.py`. One for filming: `pip install playwright && playwright install chromium`. It runs `film.py`. The intro only needs Playwright.
3. Paste the one-line prompt: `Make an Engraved Metal speaker intro and outro with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Nothing beyond Claude. Filming the intro takes about a minute on four processor cores with no graphics card. The 3D frames of the outro take the longest: up to an hour on four processor cores with no graphics card. A graphics card makes it much faster. Most of the time goes into matching your logo.
