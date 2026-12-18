# Peach Panel video style

A warm, calm personal-finance style explainer. A presenter talks from a cosy, dimly lit room with plants, and the edit cuts to clean light-grey boards: simple line drawings that fill with colour, comparison tables that fill in cell by cell, and soft peach panels with dark pill-shaped list items, always with the presenter in a rounded photo card on the right. Short white bullet lists also appear beside the presenter. It suits a careful, trustworthy explainer that walks through options and numbers.

## At a glance

| | |
|---|---|
| **Good for** | Explainers that compare options, walk through numbers or answer a money, legal, health or career question step by step. Thought leadership with clear advice. 8 to 20 minutes on YouTube. |
| **Not good for** | Software demos (no screen layouts), hype promos, fast social hooks. |
| **Best audience** | Adults weighing a decision: consumers, small-business owners, professionals. Calm, trust-first taste. |
| **Pros** | Feels honest and expert. Tables and line drawings make numbers easy to follow. Every board is simple to build in code. |
| **Cons** | Slow by design; long face stretches need a strong presenter. Tables take care to keep readable. Line drawings need an image tool for the best result. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/peach-panel
```

Then open and look at every image in `styles/peach-panel/reference/` and pull a few frames from `styles/peach-panel/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|---|---|---|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Boards, tables, panels, pills and every word | **Code: HTML and CSS in headless Chrome** (Playwright) | Required, free |
| Line drawings (a car, a house, a bank) | **OpenArt** (or a similar image tool), clean black outline drawings on white, then filled with flat colour in code; or SVG icons | Free line icons (Lucide, Tabler) drawn as SVG. Simpler, still reads |
| Photo cut-outs (an object beside the presenter) | **OpenArt**, a clean product-style photo on a plain background, cut out with rembg | A line icon instead |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: pop, item, turn, fill. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Poppins (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | None. The real figures for any table or number shown, with their source | Logo |
| Thought leadership | None | Logo; any figures, with sources |
| Social short | None | Logo |

**General vibe (no screenshots):** Every type here already needs no screenshots. If a step must show a website or app, it sits as a screenshot on a white card with a thin amber outline, but none is required.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). The presenter is on camera most of the time: centred in a warm room for talking stretches, and in a rounded photo card on the right of every board (about 20 percent of the frame width). Pick a face share of about 30 percent or more for this style; at 10 to 20 percent, show the face card only on boards. This style is not screen-share heavy.

**Does not make:** Product demo and promo (no screen layouts or product hero shots), and testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's long YouTube explainer. Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the hook with an outlined video card and a channel page, a white bullet list beside the presenter, a line-drawn car filling with colour beside the face card, a peach panel of dark pills, a comparison table under a car photo and a price, and a cut-out object beside the presenter | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: boards on the left two thirds, the face card on the right third. For 9:16, the board fills the top 60 percent and the face card sits under it, larger. For 4:5, crop to the middle and shrink the board to 70 percent of the width.
- **Presenter shots.** A dim, cosy room: a dark wall, a big plant, a lamp, warm low light. The person centred or slightly off-centre, chest up.
- **Boards.** A flat light grey `#EEEEEE`. A small dark pill title at the top centre (white text on `#2F2C2F`), a short grey sub-line in brackets, then one diagram: a black line drawing (2 px strokes) whose parts fill with flat green `#7BC67E` and yellow `#F8D868` as the voice explains them, with arrows and short labels.
- **Peach panels.** A rounded panel in soft peach `#F1D8B9` with a bold dark heading and three to five dark pill rows `#2F2C2F` (a number square, white text). Locked rows show a small padlock; they unlock as the video reaches them.
- **Tables.** A product photo and a huge bold price (about 90 px) at the top, then a clean table: dark header row, light grey zebra rows, values filling in column by column. The best or worst figure turns amber `#F5A623`.
- **Face card.** The presenter in a rounded rectangle with a thin white border and a soft shadow, right side, beside every board.
- **Lists over the presenter.** On talking shots, a short white bold heading top left with two or three "›" bullets writing on under it, and sometimes a second heading top right.
- **Section cards.** A cream-to-peach radial glow `#FCE3C3` with one centred bold title and one amber word ("The Opportunity Cost").
- **Colours.** Grey, peach, charcoal, with amber, green and yellow as the only bright colours.

### On-screen type (set in code)

- **Font:** Poppins for everything (Bold for headings and prices, Medium for pills and bullets).
- **Sizes (1920x1080):** board titles about 24 px in the dark pill; panel headings about 32 px Bold; pill rows about 24 px; bullets over the presenter: heading about 40 px Bold white, bullets about 26 px; section titles about 60 px.
- Key words in amber `#F5A623`. No more than five rows on a panel.

## Motion and pacing

- **Calm.** A hard cut about every 17 seconds on average. Long talking stretches are broken up by bullets writing on over the presenter, not by cuts.
- **Builds on boards.** The line drawing draws on, then its parts fill with colour left to right as they are named; table cells fill in one at a time; pills slide down into place one by one.
- **Face card** stays still; only the board changes.
- **Pop-ups.** Over the presenter, a small card (an outlined video thumbnail, a cut-out object) scales in from 90 to 100 percent with an amber outline, then out.
- **Section changes** use the peach glow card for about 2 seconds with a soft crossfade.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 4.5 s | Presenter talks; an amber-outlined video card pops up top right |
| 4.5 to 7.5 s | A channel page full screen, one video outlined in amber |
| 7.5 to 20 s | Presenter; a heading and bullets write on top left, a second heading top right |
| 20 to 25 s | Board: a line-drawn car fills with green and yellow, face card on the right |
| 25 to 30 s | Presenter, then a peach panel of dark pill rows with a padlock |
| 30 to 35 s | A car photo and a big price over a comparison table filling in, face card on the right |
| 35 to 39 s | Presenter with a cut-out object and two labels on the right |
| 39 to 44 s | Presenter talking |

The full inspiration video is 13 minutes with a hard cut about every 17 seconds. Speaking pace was not measured (no transcript in the cloud); aim for a calm 150 to 165 words a minute.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Warm, calm, expert, like advice from a friend who knows the subject. Give numbers slowly.
- **Music:** `sounds/music.ogg`. A light acoustic bed ("Apple Cider"), louder than usual in the source file, so keep it about 24 LU under the voice and fade it under long explanations.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `pop.ogg` | A pop-up card or cut-out object appearing | about 20 dB under the voice | "soft round pop" |
| `item.ogg` | A pill row or bullet arriving, a padlock unlocking | about 22 dB under | "soft UI select click" |
| `turn.ogg` | Cut to a board or a section card | about 20 dB under | "soft page-turn tick" |
| `fill.ogg` | A drawing filling with colour, a table filling in | about 24 dB under | "soft paper scroll, 1 s" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open with a sharp, practical question and why getting it wrong costs money or time. Then list the options as a peach panel (locked rows unlock as you reach them).
3. One board per option: a line drawing that fills as you explain it. End with a comparison table with real figures and a section card for the conclusion. Mark the figures and their sources.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. List every shot: line, type (FACE, FACE with bullets, board, panel, table, section card, pop-up) and length.
2. Make each line drawing (OpenArt outline drawing or SVG icon) and draw each board, panel and table at full size in HTML with the real words and numbers.
3. Compare every still with `examples/keyframes/` and `reference/frames/`: light grey board, thin black lines, flat fills, face card on the right.
4. Lay them out as a numbered sheet with the HeyGen cost for the face share.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face with HeyGen from the same audio: full-frame spots and the face-card spots (render once, reuse it scaled into the card).
3. Render every board as frames in headless Chrome, timing each fill, row and cell to the word that names it.
4. Edit, add the bullets over the talking shots, the sounds and the music, and encode.
5. Check every number on screen against its source.

## Do's and don'ts

- Do let colour arrive only when the voice names the thing.
- Do keep the face card on every board.
- Don't use more than one bright colour per board.
- Don't show a number without a source in the script.
- Don't copy the inspiration's set, face or channel.

## Checks

- Every figure on screen is checked against its source.
- Tables are readable at 720p.
- The face card sits in the same place on every board.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
