# Wallpaper Split video style

A bright, modern creator tutorial that looks like a desktop. Everything sits on a vivid gradient wallpaper (orange, pink, blue and purple, like a new laptop's background): a big white rounded card on the left holds a minimal black-and-white slide (a few icons, a title, a comparison table, thin line sketches) and the presenter sits in a tall rounded frame on the right; for hands-on parts the screen recording fills the frame and the presenter shrinks to a small rounded card in the corner. It suits a tutorial or review that mixes talking, simple slides and screen work.

## At a glance

| | |
|---|---|
| **Good for** | Tutorials and reviews of apps and AI tools, product walkthroughs, explainers that compare plans or options, 8 to 20 minutes. |
| **Not good for** | Calm, serious or cinematic topics; brand films; vertical-first shorts (the side-by-side layout is wide). |
| **Best audience** | Tech-curious creators, founders and solo builders on YouTube. Bright, modern, Apple-ish taste. |
| **Pros** | Instantly recognisable and colourful. Slides are minimal and quick to build. One layout handles talking, slides and screens. |
| **Cons** | The wallpaper must be colourful but not fight the content. Screen recordings carry most of the middle. A wide, side-by-side layout is awkward in 9:16. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/wallpaper-split
```

Then open and look at every image in `styles/wallpaper-split/reference/` and pull a few frames from `styles/wallpaper-split/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Wallpaper, white card, slides, icons and every word | **Code: HTML, CSS and SVG in headless Chrome** (Playwright) | Required, free |
| The gradient wallpaper | **OpenArt** (or a similar image tool) for a soft, glossy abstract gradient like a laptop wallpaper | A CSS mesh gradient in code. Flatter, still works |
| Screen recordings | **My own screen recordings** (1920x1080+, cursor visible) | Generic screens built in code for an explainer |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: pop, click, fly, slide. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Inter (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), product demo, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | Screen recordings if I want to show my own product; otherwise none | Logo; icons for the tools compared |
| Product demo | A screen recording of every step shown, 1920x1080+, cursor visible | Logo |
| Thought leadership | None | Logo; figures, with sources |

**General vibe (no screenshots):** Explainer and thought leadership need no screenshots: slides use plain black line icons and thin sketches, and any screen is a generic, unbranded window built in code. A product demo always needs my real recordings.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). The presenter is in almost every shot: in a tall rounded frame on the right beside the white slide card, or in a small rounded card in the lower right over full screen recordings, plus a few full-frame shots at the start and end. Pick about 30 percent or more; with less face, the right-hand frame shows a still photo between spoken spots. This style is screen-share heavy in its middle: tell me in stage 1 it works best with my screen recordings or screenshots.

**Does not make:** Promo, testimonial and social short (the side-by-side desktop layout is built for long, wide tutorials). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's long YouTube tutorial. Nothing in this folder was made with the prompt yet: the example is a 40 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 40 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the presenter framed on the gradient wallpaper, icons popping into a white card and flying into a stack, the title, a comparison table filling with ticks, icons with branching lines, a dark screen recording with the face card, and thin wireframe sketches | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, stack the white card on top and the presenter frame under it, on the same wallpaper. For 4:5, keep the side-by-side layout with a narrower card.
- **Wallpaper.** A vivid, smooth gradient: warm orange `#F86858` and pink `#E83878` across the top, cobalt `#1858A8` down the left, deep purple `#562261` along the bottom, softly blended like a glossy laptop wallpaper. It shows as a 20 to 30 px border around everything.
- **Split layout.** A big white card `#FFFFFF` with 16 px corners and a soft shadow on the left (about 62 percent of the width), and the presenter in a tall rounded frame on the right (about 32 percent).
- **Slides.** Minimal black on white: two to five square icon tiles (thin grey outline, black glyph), a short title in plain black text, or a clean comparison table (plan names down the left, icons across the top, blue ticks `#1D9BF0` and red crosses), or thin grey wireframe sketches of a browser, a phone and a laptop. Lots of empty space.
- **Full screen.** Screen recordings fill the frame edge to edge (often dark-mode apps), with the presenter in a small rounded card (about 14 percent of the width) in the lower right.
- **Presenter shots.** A home office with a green-lit plant shelf, a framed print and a warm window; the person centred behind a microphone, chest up, wearing a bright colour.

### On-screen type (set in code)

- **Font:** Inter (an SF Pro look-alike) for everything.
- **Sizes (1920x1080):** slide titles about 36 px Medium, centred; table labels about 26 px; small headers about 18 px grey.
- One title or one table per slide. No paragraphs.

## Motion and pacing

- **Builds in the card.** Icons pop in one by one (scale from 80 to 100 percent with a slight overshoot), then fly together into a stack and shrink into a title. Table ticks pop in column by column. Lines branch out from an icon. Sketches draw on.
- **Long shots.** A hard cut about every 27 seconds; the card changes inside the shot with quick crossfades.
- **Screens.** Full-frame recordings scroll and zoom gently toward what is clicked.
- **Transitions.** The white card shrinks away and the screen expands to full frame (or the reverse) in about 0.4 s, with the face frame sliding to its corner.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 2.5 s | The presenter full frame, framed by the gradient wallpaper |
| 2.5 to 6 s | Split: four icons pop into the white card one by one beside the presenter |
| 6 to 9 s | The icons fly together into a stack and shrink |
| 9 to 20 s | The title appears and moves to the top of the card |
| 20 to 25 s | A comparison table: icons across the top, ticks popping in column by column, the face small in the corner |
| 25 to 30 s | Icons with thin lines branching down to a play icon and a chat bubble |
| 30 to 35 s | A dark screen recording: a model menu opens under the cursor, the face card in the corner, the wallpaper returning |
| 35 to 40 s | Icons above an empty box, then thin wireframe sketches drawing on |

The full inspiration video is 17 minutes with a hard cut about every 27 seconds; most change happens inside the white card. Speaking pace was not measured (no transcript in the cloud); aim for an energetic 165 to 180 words a minute.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Energetic, friendly, a little playful, like a creator showing a friend something cool.
- **Music:** `sounds/music.ogg`. A bright, upbeat bed ("Feel good island"), about 24 LU under the voice, louder only on the title and end.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `pop.ogg` | An icon or tick popping into the card | about 22 dB under the voice | "bright small pop" |
| `click.ogg` | A click in a recording, a menu opening | about 24 dB under | "short clean UI click" |
| `fly.ogg` | Icons flying into a stack, the card expanding to full screen | about 20 dB under | "quick soft UI swoop" |
| `slide.ogg` | A title or table sliding into place | about 22 dB under | "short slide then pop" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open on the face with the news or the promise, then a split shot where the tools or options pop in as icons and become the title.
3. Compare options in one clean table, then do the hands-on part as full screen recordings with the face card, and end on the face with the verdict. Mark which slide or recording goes with each line.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. Check every screen step has a recording (or decide on generic screens for an explainer); list any missing and wait.
2. List every shot: line, layout (FACE full, split with slide, full screen with face card), the slide or recording, length.
3. Make the wallpaper once, then one still per shot at full size in HTML.
4. Compare with `examples/keyframes/` and `reference/frames/`: thin black icons, lots of white, the wallpaper border always visible.
5. Lay them out as a numbered sheet with the HeyGen cost for the face share.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face with HeyGen from the same audio (one render, reused in the tall frame and the corner card).
3. Render the slides as frames in headless Chrome, timing each icon, tick and line to its word, and cut the recordings to their lines.
4. Composite everything on the wallpaper, add the layout transitions, the sounds and the music, and encode.
5. Watch it at full size: the wallpaper border must be even all round.

## Do's and don'ts

- Do keep slides black and white on the white card; the colour lives in the wallpaper.
- Do keep the presenter's frame the same size and place in every split shot.
- Don't put more than one title or table on a slide.
- Don't copy the inspiration's set, face, logos or the brands it reviews.

## Checks

- The wallpaper border is visible and even in every shot.
- Every icon in a slide is a plain glyph, never a real company's logo unless it is mine.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
