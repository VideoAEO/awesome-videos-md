# [Style name] video style

<!-- One or two lines: what this style looks like and what kind of video it suits. -->

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/[style-folder]
```

Then open and look at every image in `styles/[style-folder]/reference/` and pull a few frames from `styles/[style-folder]/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size). If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use, and carry on.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots, tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video,** with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** | Required |
| Images | [for example OpenArt, or "none, drawn in code"] | [a free route: any image tool the person has, or drawn in code] |
| Sound effects | The set in `sounds/`, included | Already included. Custom ones with **ElevenLabs** on request |
| Music | `sounds/music.ogg`, included | Already included |
| Voice | | The person's own recording or any text-to-speech |
| Assembly | | |

<!-- Rule: say which tools are required. If the style cannot exist without a tool (for example an image generator), mark it Required and have stage 1 stop until it is connected. Every other paid tool needs a free fallback in this table. Sound effects and music always ship in sounds/ (public domain only), so the video has sound with no extra tool. -->

## Reference images

<!-- A table of what is in reference/ and examples/, and how the agent uses each folder:
     reference/stills/  raw pictures before words (the target for generated images; also given to the image tool as a style reference)
     reference/frames/  frames from the finished video (the target for type and layout)
     reference/avoid/   optional: off-style results, so the agent knows what to reject
     End with: copy the look, not the content. -->

## Look

<!-- Layouts, colour roles, type rules. -->

## Motion and pacing

<!-- How things enter and leave, how long shots hold, when to cut. -->

## Sound

<!-- Name one recommended ElevenLabs voice: its name, voice ID, model and settings. It must be a public library voice anyone can use, never a private or cloned voice. -->
<!-- Voice direction, music, and a table of this style's sound effects: sound, what it is for, the prompt that makes it. -->

## Build steps

<!-- Split in three: the script (stage 2, text only, then wait for a yes), the storyboard (stage 4, then wait for a yes), the final video (stage 6).
     Say where the agent gives reference images to the image tool, and where it compares its own stills and frames with reference/. -->

## Do's and don'ts

<!-- Guardrails for this style. -->

## Checks

<!-- What to verify before calling the video done. -->
