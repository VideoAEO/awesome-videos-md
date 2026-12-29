# Tools for Toy Orbit

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole job | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Draws the intro | Headless Chrome with Playwright | Required | Free |
| Draws the outro | three.js in headless Chrome with Playwright | Required | Free |
| Loads the 3D library | Node.js (npm) | Required | Free |
| Joining frames and sound | ffmpeg | Required | Free |
| Fonts | Bricolage Grotesque and Hanken Grotesk (Google Fonts), or your own | Required | Free |
| The speaker | A clip you film, or one of your own avatar | Required | Free if you film it |
| Your logo | An SVG file | Required | Free |

Required: the style can't be made without it. Prices from each tool's own site, 23 Dec 2026.
<!-- glance:end -->

How each tool was chosen is in [`tools.md`](../../tools.md) at the top of the repo.

## Set up

1. Install [Claude Code](https://claude.com/claude-code), [ffmpeg](https://ffmpeg.org) (`brew install ffmpeg` on a Mac) and Python 3.
2. `pip install playwright && playwright install chromium`, then Node.js, then `npm install three@0.188.0` inside the `kit/` folder. The intro only needs Playwright.
3. Paste the one-line prompt: `Make a Toy Orbit speaker intro and outro with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Nothing beyond Claude. Filming the intro takes about a minute on four processor cores with no graphics card. The outro takes a few minutes at most. Most of the time goes into matching your logo.
