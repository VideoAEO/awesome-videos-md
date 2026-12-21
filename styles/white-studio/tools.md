# Tools for White Studio

How each tool was chosen, its pros and cons, and what to use for a job this style doesn't cover: [`tools.md`](../../tools.md) at the top of the repo. The rule there: always the tool that gives the highest-quality result.

Only Claude and the free tools are required. The paid tools give the best result, and each has a free fallback.

| Tool | What it does here | Free or paid | Without it |
|------|-------------------|--------------|------------|
| [Claude Code](https://claude.com/claude-code) | The agent. Writes the line, plans the shots, cuts and types | Paid | Required |
| Your own camera or phone footage | The person in the studio, the over-the-shoulder shot, the filled studio. The best result | Free | OpenArt, or a still with a slow push |
| [OpenArt](https://openart.ai) (or a similar image and video tool) | Generated footage: one still of the person, then each shot from it with image-to-video; the macro texture clip. Picked as the highest-quality route to photoreal footage when you can't film | Paid, optional | A still photo with a slow push. Loses most of the life |
| Python 3 with Pillow and NumPy | The typed lines and closing line over the footage (`kit/studio.py`), mapping your screen onto the laptop | Free | Required. `pip install pillow numpy` |
| [ElevenLabs](https://elevenlabs.io) | Custom sound effects; one closing voice line only if asked (voice "Bill - Warm, Trusted, Authoritative", ID `qPESHlSSuE2QWQXMt6DT`) | Paid, optional | No voice (the default). Sounds and music are in `sounds/` |
| [ffmpeg](https://ffmpeg.org) | Cuts, encodes and mixes | Free | Required |
| [Inter](https://fonts.google.com/specimen/Inter) font | Every word | Free | Required |

## What it costs

With your own footage it costs nothing beyond Claude. Generated footage is one still plus four or five image-to-video clips. Check the current OpenArt and ElevenLabs prices before starting; the prompt tells the agent to say the total first.

## A better tool we don't have yet

A video model that keeps one person consistent across shots from a single reference (character reference) would make the generated route much more reliable. Use one if your video tool offers it.

## Set up

1. Install Claude Code and sign in.
2. Optional: connect OpenArt (or a similar image and video tool) and ElevenLabs to Claude.
3. Install ffmpeg and Node, then run `pip install pillow numpy` and `npm i playwright && npx playwright install chromium`.
4. Install the fonts named above.
5. Make an empty folder for the video and open Claude Code in it.
6. Paste this line. Claude asks what video you want and takes it from there:

   ```
   Make a White Studio video with https://github.com/VideoAEO/awesome-videos-md
   ```
