# Wallpaper Split video style

A bright, modern creator tutorial that looks like a laptop desktop. Everything sits on a vivid gradient wallpaper (amber and coral across the top, cyan and cobalt down the left, navy and violet along the bottom). It opens with a big white rounded card on the left, where minimal black line icons pop in, fly into a stack and become a title, and the presenter stands in a tall rounded frame on the right. Then the white slide takes the whole frame, or a screen recording fills the frame inside a thin wallpaper border, and the presenter shrinks to a small rounded card in the lower right, talking the whole way through. It suits a long tutorial or review that mixes talking, simple slides and a lot of screen work.

> **Credit.** This style is inspired by [Starting a Solo AI Business Using The New X Subscription](https://www.youtube.com/watch?v=F3MEjYzc1OY) by Paul J Lipsky. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



This is a **face-led** style: in the source the presenter is on screen for almost the whole video. Here the face is a HeyGen digital twin, and because that is the most expensive part of the video, **you choose how much face to use** (see "Presenter: how much face" below). The slides and screens carry the video at every face amount.

## At a glance

| | |
|---|---|
| **Good for** | Tutorials and reviews of apps and AI tools, building something live on screen, comparing plans or options, explainers of 8 to 20 minutes. |
| **Not good for** | Short promos and ads; calm, serious or cinematic topics; brand films; vertical-first shorts (the side-by-side layout is wide). |
| **Best audience** | Tech-curious creators, founders, solo builders and marketers on YouTube. Bright, modern, Apple-ish taste. |
| **Pros** | Instantly recognisable and colourful. Slides are minimal and fast to build in code. Three layouts cover talking, slides and screens. Works at any face amount. |
| **Cons** | Long videos: a lot of HeyGen time at the heavy face amount. The screen recordings carry most of the middle, so the quality of my recordings is the quality of the video. The side-by-side layout is awkward in 9:16. |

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
| Wallpaper, white card, slides, icons, tables, lines, sketches, layout moves and every word | **Code**: `kit/wallsplit.py` (Pillow and NumPy), or HTML, CSS and SVG in headless Chrome (Playwright) if you prefer | Required, free |
| The gradient wallpaper | **Code** (`wallpaper()` in the kit), which matches the reference colours. **OpenArt** (or a similar image tool) only if I want a glossier, more painterly wallpaper | Already free |
| Screen recordings | **My own screen recordings** (1920x1080 or larger, cursor visible, dark or light mode) | Generic, unbranded screens built in code for an explainer |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, only for the seconds the face is on screen at the face amount I picked | Leave the face out (the "noface" layouts in the kit), or film yourself in a home office. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: pop, click, fly, slide. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`, only if I ask for music (the style runs on the voice alone by default) | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. HeyGen gets this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Inter (free, Google Fonts), `kit/mix.py` for the sound | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), product demo, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | Screen recordings if I want to show my own product; otherwise none | Logo; my own icons for the tools compared |
| Product demo | A screen recording of every step shown, 1920x1080 or larger, cursor visible, no notifications | Logo; a phone recording if the product has an app |
| Thought leadership | None | Logo; figures, with sources |

**General vibe (no screenshots):** Explainer and thought leadership need no screenshots: slides use plain black line icons, thin lines and thin wireframe sketches, and any screen is a generic, unbranded window built in code. A product demo always needs my real recordings.

**Presenter:** see "Presenter: how much face" below. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face minutes times the price). This style is screen-share heavy in its middle: tell me in stage 1 it works best with my screen recordings or screenshots.

**Does not make:** Promo, testimonial and social short (the desktop layout is built for long, wide tutorials). Suggest a style from `styles/index.md` that does.

### Presenter: how much face

These videos are long (8 to 20 minutes) and in the source the face is on screen almost all the time: about 7 percent of the time in the tall split frame, about 4 percent full frame, and about 89 percent as the small corner card. Rendering all of that with HeyGen is costly, so the face amount is my choice. Offer these four, with the rough HeyGen cost of each for my length, and recommend Light or Medium:

| Choice | What shows the face | Face minutes in a 15 min video |
|---|---|---|
| **Light, about 10%** | The opening split and full-frame face (first 20 to 40 s), one full-frame check-in in the middle, and the closing full-frame verdict. Everywhere else the corner card is off (layout "noface"): white slides fill the frame and screens sit in the wallpaper border alone | about 1.5 |
| **Medium, about 20% (recommended)** | Light, plus the corner card on the talk-led stretches: every white slide (tables, icons, lines, sketches) and the first 10 to 20 s of each screen section, then the card slides out while the screen work runs | about 3 |
| **Heavy, about 30%** | Medium, plus the corner card over every screen section where I am explaining rather than clicking | about 4.5 |
| **Full, like the source** | The corner card on screen the whole time | about 15 |

Rules for every face amount:

- The voice never stops when the face goes; only the picture changes. Bill speaks the whole script.
- The face enters and leaves with the layout move (0.4 s): the corner card slides in from the right edge or shrinks out toward it, never a fade or a pop.
- Render only the face minutes. Cut the Bill voice-over into the face stretches, render each with HeyGen in one go, and reuse the same render for the tall split frame, the full frame and the corner card (crop it, never re-render a stretch for a different size).
- Show the face early: the first shot of the video is the presenter, full frame or in the split.
- Keep the face card the same size and in the same place every time it shows.

## Reference images

This style was added from a creator's 17 minute YouTube tutorial. Nothing in this folder was made with the prompt yet: the example is a 40 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move). Because the source is long and the face is everywhere, the reference frames are taken from key moments across the whole video, not just the start.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 40 second reel of the inspiration video, 16:9, 720p, with its own voice: the presenter framed on the wallpaper, icons popping into the white card and flying into a stack, the title, a comparison table filling with ticks, icons with branching lines, a dark screen recording with the face card, thin wireframe sketches | Watch it first, start to end. It is the source of truth for the look, the layout moves and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | One frame per moment of the reel (`01` to `05`) | Check every still and shot you make against them |
| `reference/frames/` | 15 finished frames from across the whole 17 minutes (see the table below) | The target for layout, type size, colours, the wallpaper border and how little text there is |
| `reference/stills/wallpaper-code.jpg` | The wallpaper as `kit/wallsplit.py` draws it | Compare your wallpaper with this and with the frames |

| Frame | Source time | Layout | What it shows |
|---|---|---|---|
| `01` | 0:03 | split | The first icon popping into the empty white card; presenter in the tall frame |
| `02` | 0:22 | split | Title at the top of the card; icons overlapping in a stack |
| `03` | 0:45 | split | The title on the left, thin lines branching to four icons, a line-drawn shop on the right |
| `04` | 1:06 | white | Full-bleed white slide: four icon tiles in a faint box; corner card |
| `05` | 1:26 | white | The comparison table filling with blue ticks, column by column |
| `06` | 1:56 | split | A phone recording in a rounded frame beside the presenter (the split used for a phone app) |
| `07` | 2:08 | screen | A code diff recording in the wallpaper border, corner card |
| `08` | 3:18 | white | Four icon tiles alone on white, corner card |
| `09` | 4:12 | screen | A dark chat app recording, the prompt typed in, corner card |
| `10` | 5:45 | face | The presenter full frame inside the wallpaper border (a mid-video check-in) |
| `11` | 6:45 | screen | A long answer in a dark app, the next prompt being typed |
| `12` | 8:42 | screen | A dark image tool, the sidebar and results grid |
| `13` | 10:04 | white | Icons with dashed lines down into an empty box (a plan being built) |
| `14` | 11:30 | screen | A light web app in a browser window inside the wallpaper border |
| `15` | 16:25 | face | The closing full-frame verdict |

The video in `examples/preview.mp4` is the source of truth. The frames are supporting context: look at them whenever you make or judge a still or a shot. Where a frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face, their set or the brands they review in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080; all numbers below are for that size and scale with the frame height. For 9:16 (1080x1920): the split stacks the white card on top (full width minus the border, 4:3) and the presenter frame under it on the same wallpaper; white slides stay full-bleed with the corner card larger (about 30 percent of the width); screens sit in the middle band with wallpaper above and below. For 4:5 (1080x1350): keep the side-by-side split with a narrower card (about 58 percent of the width) and a taller presenter frame.
- **Wallpaper.** A vivid, smooth, glossy gradient like a new laptop's desktop: warm amber `#EAAC6B` in the top left, coral `#F25A52` and pink `#E0407A` across the top, magenta `#C33586` top right, bright cyan blue `#20A3DA` down the left middle, cobalt `#1153A1` bottom left, deep navy `#13258A` bottom centre, violet `#6123C5` bottom right, plum `#A12FA8` right middle. Soft blends, no shapes, no hard edges, very fine grain. It never carries words. One wallpaper for the whole video.
- **Three layouts, plus the full face.** Every shot is one of these:
  - *Split* (the opening, and any time the presenter talks over a simple build): a white card `#FFFFFF`, 16 px corners and a soft shadow, at x 81 to 1271, y 165 to 915 (62 percent of the width, vertically centred), and the presenter in a tall rounded frame on the right, x about 1320 to 1838, y 75 to 1005. Wallpaper all round.
  - *White* (most slides): the white slide fills the whole frame edge to edge, no wallpaper, and the presenter sits in the corner card.
  - *Screen* (hands-on parts): the screen recording fills the frame inside a thin wallpaper border (about 33 px at the sides, about 20 px top and bottom), 14 px corners, with the corner card over its lower right.
  - *Face* (the first seconds, mid-video check-ins, the verdict): the presenter full frame inside the same 33 px wallpaper border, 16 px corners.
- **Corner card.** A rounded rectangle (16 px corners, soft shadow), 291 x 303 px, 37 px from the right edge and 22 px from the bottom: about 15 percent of the width, a touch taller than wide, the presenter chest up and centred. Same size and place every time.
- **Slides.** Black on white, lots of empty space. Built from a small kit of parts:
  - *Icon tiles:* square white tiles, 84 to 110 px, light grey outline `#CDCDCD` about 1.5 px, 6 percent corners, a solid black line glyph in the middle at about half the tile. Two to five in a row, 24 px apart, or stacked in a column.
  - *Title:* one short line, Inter Medium, black `#111111`, at the top centre of the card or beside an icon stack.
  - *Comparison table:* plan names down the left (Inter Medium, 30 px), small glyphs across the top with grey labels under them (18 px, `#787878`), dotted grey rules between rows, blue ticks `#1D9BF0` and red crosses `#E8385C` in small filled circles (26 px), and short figures in the last column ("4x", "50x").
  - *Lines:* thin black curves (2 to 3 px) branching from one icon or title to several, or dashed grey lines down from icons into an empty box.
  - *Sketches:* thin grey (`#969696`, 2 px) wireframes of a browser window, a phone and a laptop, a pill-shaped black button, never filled.
  - *Line-drawn objects:* one simple outline drawing at most (a shop front, a box), same 2 px grey or black line.
- **Screens.** My recordings, square on, never tilted, often dark-mode apps; a phone app goes in a tall rounded frame in the split, beside the presenter. Generic code-built screens in general vibe: a dark window `#161618` with a sidebar, a prompt box and grey text lines.
- **Presenter.** A home office: a warm practical lamp, shelves, a plant, a window or a framed print, soft blue or cool fill light behind; chest up, centred, a microphone in front, a plain bright T-shirt. With HeyGen, use my own twin in a similar warm, lived-in room; never the source's set or face.
- **Colour.** Colour lives in the wallpaper and in my screens. Slides are black, white and grey, with blue ticks, red crosses and nothing else. Nothing glows.

### On-screen type (set in code)

- **Font:** Inter (an SF Pro look-alike, free on Google Fonts) for everything: Medium for titles, table names and labels; SemiBold for figures.
- **Sizes (1920x1080):** slide titles 40 to 54 px; a title in the split card about 36 px; table names 30 px; figures 26 px; small grey labels 18 px. Nothing under 18 px.
- **Amount:** one title, one row of icons or one table per slide. No paragraphs, no bullet lists, no captions over screens.
- **Case:** title case for product and plan names, sentence case for everything else.

## Motion and pacing

- **Pace.** The source runs a long take of steady talking (estimated from watching it, no transcript): about 175 to 190 words a minute, fast and continuous, only about five pauses longer than 0.3 s a minute; the voice is on about 80 percent of the time. Bill at normal speed lands near 160 to 170; write tight lines so it never drags.
- **Cuts are rare; the slide changes inside the shot.** The full video has a hard cut about every 25 to 30 seconds (40 cuts in 16.6 minutes), and most of them cluster in the first 2.5 minutes (the build of the plan table) and the last 3 minutes. In between, a screen section can run for several minutes, with the screen itself scrolling and typing.
- **Builds in the card** (the signature move, the first 20 seconds): icons pop in one at a time, about 0.28 s apart, each scaling from 80 to 104 to 100 percent over about 0.22 s; then they slide together into an overlapping stack (each tile 10 px up and right of the last), shrink to about 65 percent and move to the left of the card in 0.55 s while the title fades in beside them; the title then slides to the top of the card. Every build lands on a spoken word.
- **Table build.** The header glyphs are in place first; ticks and crosses pop in column by column, about 0.3 to 0.35 s apart, rows a hair after each other (0.06 s) so a column ripples down; the figures in the last column appear with the last column.
- **Lines and sketches.** Lines grow from their start in about 0.5 s on an ease in-out, the far icons popping in as each line arrives; sketches draw on segment by segment over about 1 s.
- **Layout moves.** Every change of layout is a 0.4 s move with an ease in-out, never a cut: the white card grows from the split to full frame while the presenter frame shrinks into the corner card; a screen grows from the centre of the white slide to its bordered place; the corner card slides in from or out toward the right edge. The wallpaper never moves.
- **Screens.** Recordings play at real speed or up to 1.5 times faster; long waits are cut out with a hard cut inside the screen. Cursor visible. Zoom in on a small detail only when it cannot be read (a gentle push to about 1.4 times over 0.6 s, and back).
- **Mid-video check-in.** Every 4 to 6 minutes, a few seconds of the face full frame to reset attention (at every face amount, these count toward the face minutes).
- **End.** The verdict full frame on the face; no end card, no logo sting.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 2.5 s | The presenter full frame, framed by the gradient wallpaper |
| 2.5 to 6 s | Split: four icons pop into the white card one by one beside the presenter |
| 6 to 9 s | The icons fly together into a stack and shrink |
| 9 to 20 s | The title appears and moves to the top of the card |
| 20 to 25 s | A comparison table: icons across the top, ticks popping in column by column, the face small in the corner |
| 25 to 30 s | Icons with thin lines branching down to a play icon and a chat bubble |
| 30 to 35 s | A dark screen recording: a menu opens under the cursor, the face card in the corner, the wallpaper returning |
| 35 to 40 s | Icons above an empty box, then thin wireframe sketches drawing on |

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed (never slowed). Tell me which voice you are using when you show the script, and use a different one if I name it. Energetic, friendly, a little playful, like a creator showing a friend something cool. One take per section so the pace flows; HeyGen gets the same audio.
- **Music:** none by default. The source runs on the voice alone (its pauses sit near silence, about 52 dB down). If I ask for music, use `sounds/music.ogg` very low, about 26 LU under the voice, lifted 6 dB on the opening split and the verdict only.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic landing or a layout move, never every word, and none during screen sections except real clicks I ask for. About two to four effects in a 10 second build, then none for long stretches.

| File | Where it lands | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `pop.ogg` | The frame each icon tile or tick reaches full size (one pop per icon; in a table, one pop per column, not per tick) | about 22 dB under the voice peak | "bright small pop" |
| `fly.ogg` | The first frame of a layout move (split to white, white to screen) and the icons flying into a stack | about 20 dB under | "quick soft UI swoop" |
| `slide.ogg` | A title sliding into place, the corner card sliding in | about 22 dB under | "short slide then pop" |
| `click.ogg` | A real click in a recording, only where it matters (a menu opening, a send button) | about 24 dB under | "short clean UI click" |

- **Mix:** voice normalised to -16 LUFS; effects at the levels above (peak against the voice peak); effects of the same kind at least 0.12 s apart; then the whole mix to -14 LUFS with a true peak of -1.5 dB. `kit/mix.py` does all of this from a cue list.

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph, at about 165 words a minute for the length I asked for. Every claim comes from my content.
2. Mark every line with its layout and beat: FACE (full frame), SPLIT (and the build in the card), WHITE (title, icons, table, lines or sketches) or SCREEN (which recording, from what second). Mark which lines show the face under the face amount I picked (see "Presenter: how much face"), and add up the face minutes.
3. Shape: open on the face with the news or the promise (5 to 10 s); a split where the options pop in as icons and become the title; one clean comparison table on white; the hands-on part as screen sections with a face check-in every 4 to 6 minutes; end on the face with the verdict.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. Check every SCREEN line has a recording (or decide on generic screens for an explainer); list any missing and wait.
2. List every shot: time, line, layout, the build or recording, the face on or off, the layout move into it, and the sound cue.
3. Cost: the face minutes times HeyGen's current price, plus the ElevenLabs characters. Tell me the total.
4. Draw one still per shot at full size with `kit/wallsplit.py` (`compose`, `layout_boxes`, `icon_row_card`, `table`, `branches`, `sketch`), using `presenter_placeholder` for the face until HeyGen renders it, and my recordings' frames for screens.
5. Compare every still with `reference/frames/`: the same wallpaper border, the white card in the same place, thin black icons, lots of white, the corner card the same size.
6. Lay them out as a numbered sheet with the voice line, the face on or off, and the sound under each.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill, one take per section, with word timings.
2. Cut the voice into the face stretches and render each with HeyGen (Avatar 6, 1080p, my twin, a warm home-office background). One render per stretch, reused for every size it appears at.
3. Write a timeline like `kit/demo.py`: for each frame, the layout (or the move between two, 0.4 s), the slide state (which icons have popped, how far the lines have grown, which ticks are in) timed to the words, the screen frame, the face frame. Render at 30 fps (`python3 demo.py frames DIR` shows the pattern; split the frame range across processes for speed).
4. Read recordings frame by frame with ffmpeg; cut long waits; speed up to 1.5 times at most.
5. Write the cue list (`[seconds, "pop"]` ...) from the same timeline and run `kit/mix.py voice.wav cues.json mix.wav` (add `--music` only if I asked for music).
6. Encode: `ffmpeg -framerate 30 -i frames/%05d.png -i mix.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 192k -shortest video.mp4`.
7. Run the checks below, then hand me one MP4 and tell me what it cost.

## Do's and don'ts

- Do open on the face, then the split build: icons popping into the white card one by one and turning into the title.
- Do keep slides black and white on white; the colour lives in the wallpaper and the screens.
- Do keep the corner card and the split's presenter frame the same size and place in every shot.
- Do change layouts with a 0.4 s move, and change slides inside the shot; save hard cuts for a new section.
- Do keep the wallpaper border even on every screen and face shot.
- Do follow the face amount I picked, and render only those minutes.
- Don't put more than one title, icon row or table on a slide, or write paragraphs or captions over screens.
- Don't use real company logos as icons unless they are mine; use plain glyphs.
- Don't add music or effects under screen work by default; the voice carries it.
- Don't copy the inspiration's set, face, words, logos or the brands it reviews.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video (a split, a white slide, a screen) look like the same series as `reference/frames/`, without any of the source's face, set, words or brands.
- The wallpaper border is visible and even on every split, screen and face shot; white slides are full-bleed.
- Every icon is a plain glyph, never a real company's logo unless it is mine.
- The face shows only where the face amount I picked says, enters and leaves with a layout move, and its lips match the voice.
- Every icon, tick and line lands on its spoken word; every layout move is 0.4 s.
- Every on-screen word is spelled right, and nothing is cut off or too small to read on a phone (nothing under 18 px at 1920x1080).
- The voice is clear for the whole video; effects sit under it at the mix levels and none falls during screen work unless I asked.
- The mix measures -14 LUFS, true peak -1.5 dB, and the final file plays from start to end with sound.
