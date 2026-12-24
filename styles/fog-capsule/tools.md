# Tools for Fog Capsule

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

No optional paid tools are needed. Everything else on the list is free.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Every scene | Chrome | Required | Free |
| The coloured edge | Python with OpenCV | Required | Free |
| Font | DM Sans (Google Fonts) | Required | Free |
| Joins the frames into a video | ffmpeg | Required | Free |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the script, builds the scenes and films them. The example was made on Claude Opus 5.6 | Paid | Required |
| Google Chrome and Playwright for Python | Draws every scene and films it frame by frame | Free | Required. `pip install playwright`, plus normal Google Chrome. No graphics card needed |
| Python with OpenCV | Adds the coloured edge | Free | Required. `pip install opencv-python numpy` |
| [ffmpeg](https://ffmpeg.org) | Joins the frames into a video | Free | Required. `brew install ffmpeg` on a Mac |
| [DM Sans](https://fonts.google.com/specimen/DM+Sans) font | All the type | Free | Included in `kit/fonts/` (Open Font License) |

## Set up

1. Install Claude Code, Chrome, ffmpeg, Python 3 and the packages above.
2. Paste the one-line prompt: `Make a Fog Capsule video with https://github.com/VideoAEO/awesome-videos-md`

## What it costs

Our example cost nothing beyond Claude: no images, no clips, no sound. It took under two minutes to film and assemble on four processor cores with no graphics card.
