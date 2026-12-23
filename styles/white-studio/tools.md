# Tools for White Studio

<!-- glance:start -->
## Required or optional, free or paid

The only thing you have to pay for is Claude. Claude Code comes with the Claude Pro plan ($20 a month). Every other required tool is free.

Optional paid extras: OpenArt and ElevenLabs. ElevenLabs has a free plan to try. Skip them and the video still gets made; the table says what changes.

| Job | Tool | Do you need it? | Cost |
|---|---|---|---|
| Runs the whole video | Claude Code | Required | Paid (Claude Pro plan, $20 a month) |
| Cutting the person out every frame | rembg (isnet-general-use) with kit/matte.py and kit/fixmatte.py | Required. For the words-behind shot | Free |
| Pinning your page onto the laptop | OpenCV tracking (kit/track.py) | Required. For the laptop shot | Free |
| Every word, the shop page, the logo | Python with Pillow and NumPy (kit/ws.py, kit/render.py) | Required | Free |
| Font | Inter (Google Fonts) | Required | Free |
| Encoding and sound mix | ffmpeg | Required | Free |
| Sound effects and music | Public-domain set that ships with the style | Included | Free (Comes with the style) |
| The person in the studio, over the shoulder, the filled studio | Your own phone or camera footage against a plain light wall | Optional. Without it: best result; otherwise generate it with OpenArt | Free |
| Generated stills of the person and rooms | OpenArt, Nano Banana 2 (one still, then every other still from it) | Optional. Without it: your own photos | Paid (About 20 credits a still. Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Generated motion | OpenArt image-to-video (Veo 3.1 lite) | Optional. Without it: a still with a slow push in code; loses most of the life | Paid (About 120 credits a 4 s clip. Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Closing texture | OpenArt macro clip, or your own close-up footage | Optional. Without it: a still macro photo with a slow drift | Paid (Plans from $14 a month in credits. $34 a month plan for commercial use) |
| Your result on screen | Your own screen recording or screenshots | Optional. Without it: a simple page built in code | Free |
| Closing voice line | ElevenLabs (voice Bill) | Optional. Without it: no voice; the spot works on music alone | Free or paid (Free plan: 10,000 credits a month, personal use only. $6 a month to use it commercially) |

Required: the style can't be made without it. Included: comes in this folder. Promos only: needed only when the video shows your real product. Optional: the video still gets made without it. Prices from each tool's own site, 23 Dec 2026. Setup details are in the table below.
<!-- glance:end -->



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
