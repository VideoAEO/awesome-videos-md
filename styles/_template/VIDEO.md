# [Style name] video style

<!-- One or two lines: what this style looks like and what kind of video it suits. -->

> **Credit.** This style is inspired by [<original video title>](<link to the original video>) by <creator or company>. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.

## At a glance

<!-- Five rows, one or two short sentences each, so a person can tell in seconds whether this style fits their video. Good for: the video types and topics it does best. Not good for: the types and topics it can't do well, and why. Best audience: who the finished video suits (platform, industry, age, taste). Pros: what this look does better than other styles. Cons: cost, required tools or assets, and where it struggles. -->

| | |
|---|---|
| **Good for** | |
| **Not good for** | |
| **Best audience** | |
| **Pros** | |
| **Cons** | |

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

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** | Required |
| Images | [for example OpenArt, or "none, drawn in code"] | [a free route: any image tool the person has, or drawn in code] |
| Sound effects | The set in `sounds/`, included | Already included. Custom ones with **ElevenLabs** on request |
| Music | `sounds/music.ogg`, included | Already included |
| Voice | | The person's own recording or any text-to-speech |
| Assembly | | |

<!-- Rule: pick each tool from the top-level tools.md, always the one that gives the highest-quality result for this look (for example OpenArt for illustrated or realistic 3D, Blender for model-based 3D, code for every on-screen word). Say which tools are required. If the style cannot exist without a tool (for example an image generator), mark it Required and have stage 1 stop until it is connected. Every other paid tool needs a free fallback in this table. Sound effects and music always ship in sounds/ (public domain only), so the video has sound with no extra tool. -->

## Video type and assets

<!-- Rule: use only the types listed in playbook.md ("Video types"). For each type this style makes, say exactly which assets the person must send, how many (tie the count to the script, e.g. "one per shot that shows the product") and the minimum size. "None" is a fine answer. Promo, product demo and testimonial always need real assets; explainer, thought leadership and social short never require product screenshots (the person can choose the general vibe, see playbook.md). List the types the style does not make, so the agent can point to another style. Keep this shape: Types line, table, Does not make line. -->

**Types:** [types from playbook.md that this style makes]

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| [Type] | [e.g. product screenshots: at least one per shot that shows the product, PNG or JPG, at least 1080 px on the short side] | [e.g. logo] |

**General vibe (no screenshots):** [which of this style's types can be made without the person's product screenshots, and what replaces the screens: generic unbranded UI built in code, or the style's own visuals. Promo, product demo and testimonial always need the real assets. If the style never shows screens, write "Every type here already needs no screenshots."]

**Presenter (face styles only, otherwise delete):** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: give the rough cost of each choice. [Where the face spots go in this style.] [If screen-share heavy: "This style performs best with your screen recordings or screenshots; tell the person this in stage 1."]

**Does not make:** [types, and why]. Suggest a style from `styles/index.md` that does.

## Reference images

<!-- A table of what is in reference/ and examples/, and how the agent uses each folder:
     reference/stills/  raw pictures before words (the target for generated images; also given to the image tool as a style reference)
     reference/frames/  frames from the finished video (the target for type and layout)
     reference/avoid/   optional: off-style results, so the agent knows what to reject
     examples/keyframes/ 4 to 6 key frames from the example video made with this prompt, one per scene (01.jpg, 02.jpg ...)
     Say that the video in examples/preview.mp4 is the source of truth, the key frames are supporting context to check every still and shot against, and where they differ the video wins.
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

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
