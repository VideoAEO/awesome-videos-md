# Ripple Pill video style

A bright, clean product promo in white and electric blue. A big word sits on a fine crosshair grid, then a blue pill counter pushes in, wrapped in soft concentric blue ripples, and counts up. An app tile in the middle pulls in thin lines from both sides while rows of question chips drift past below. The frame floods royal blue and a tilted white product panel slides up while a cursor picks an option. It ends on one sentence that types itself out, key words in blue. It suits a developer tool or AI product promo with a big number and one clear claim.

> **Credit.** This style is inspired by a promo for Backboard.io by [beliv8 motion](https://dribbble.com/beliv8motion). All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Software and AI product promos and launch videos (15 to 45 seconds) with a big number ("17,000+ models"), feature promos with one product panel, short explainers of what a tool connects or replaces. |
| **Not good for** | Thought leadership, testimonials and long tutorials: words come one phrase at a time and the screens are short. Warm, lifestyle or dark brands. |
| **Best audience** | Developers, product and data teams, and buyers of AI and infrastructure tools. Clean, technical, trustworthy taste. |
| **Pros** | Very readable: dark type on white, one blue. The ripple pill makes any number feel big. Built fully in code, so changes are cheap and every word is sharp. |
| **Cons** | Needs at least one real number and one product panel for a promo. Blue on white can look generic if the words are dull. Gets repetitive past about 45 seconds. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/ripple-pill
```

Then open and look at every image in `styles/ripple-pill/reference/` and pull a few frames from `styles/ripple-pill/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Everything on screen | **Code: HTML, CSS and JavaScript in headless Chrome** (Playwright or Puppeteer), rendered frame by frame: words, grid, ripples, counter, chips, lines, panels, cursor. Start from `kit/ripple.py` for the ripple pill | Required, free |
| Product panel | My screenshot, redrawn as a clean light panel in HTML and CSS with CSS 3D tilt | A generic panel in code for general vibe |
| Sound effects | The set in `sounds/`: pop, type, whoosh, click, tick. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo (short), explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | A logo (SVG or transparent PNG). One to three product screenshots, light mode, 1600 px wide or more (one per panel shot). The real figure for the counter | The list of things the product connects (for the question chips); brand blue |
| Product demo | A screenshot of every step (1600 px wide+) and a logo. Three to five steps | A screen recording to copy the order of clicks |
| Explainer | None in general vibe | Own screenshots; a logo |
| Social short | None in general vibe | A logo; one number |

**General vibe (no screenshots):** Explainer and social short need no screenshots: the panel is a generic, unbranded list built in code ("Select option", a search bar, five grey rows with one blue tick). Promo and product demo always need my real screenshots and real figures.

**Does not make:** thought leadership (no room for an argument; it is built around a product) and testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (15 second promo, 16:9, 736x414, 30 fps, no sound) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six key frames, one per scene: the big word on the crosshair grid (0 s), the ripple pill counting (2.5 s), the app tile with converging lines (5.5 s), question chips drifting below the tile (7.0 s), the blue page with the tilted panel and cursor (10.5 s), the closing sentence (14.5 s) | Check every still and shot you make against them |
| `reference/inspiration/` | 15 frames across the whole video, named by their time in seconds | The target for colours, shapes, light and layout |
| `reference/frames/` | 5 frames with words on screen | The target for type: size, weight, placement and how few words there are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to someone else: never use its logo, wordmark, names, words, figures, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** Made for 16:9, 1920x1080. For 9:16 (1080x1920), the pill and words sit in the middle third, chips run in four rows below, the panel fills about 90 percent of the width. For 4:5 (1080x1350), keep the 16:9 layout with the pill at about 70 percent of the width. Sizes below are for 1920x1080; scale them to the short side.
- **White page.** Pure white `#FEFEFE` with a faint blue glow `#D2E5F7` in one corner. A fine crosshair grid (hairlines `#1A1A1A` at 15 percent, with small + marks at the crossings) behind the opening word only.
- **Electric blue.** One blue family only: `#1871E5` main, `#0B36B4` deep, `#54A0EB` light, `#D2E5F7` pale.
- **The ripple pill.** A solid blue pill (about 560x140 px) holding a white number, wrapped in five or six soft concentric rounded rings that fade from `#54A0EB` to near white, each one larger and paler.
- **App tile.** A white rounded square (about 140 px, 28 px corners) with a soft shadow and a blue waveform icon in the middle. Thin grey lines (`#9AA6B8`, 1 px) run in from both edges and converge on it, with small dots travelling along them.
- **Question chips.** Rows of small pills: blue fill with white text and white fill with grey text, alternating, about 32 px tall, drifting sideways in opposite directions per row.
- **Blue screen.** One full-frame royal blue page `#0B36B4` to `#1871E5`, a large white panel tilted back in 3D with a soft shadow, a white hand cursor, and a short line of white words at the top.
- **Closing line.** Black words on white, one sentence, two or three key words in blue.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts). Opening word Medium about 200 px, `#111111`, the last letters may be blue. Pill number SemiBold about 72 px white. Closing sentence Regular about 64 px, `#111111`, key words `#1871E5`.
- **Chips:** Inter Regular about 16 px.
- **Typing:** words type in letter by letter at about 22 characters a second, each new word sliding in from a soft blur.

## Motion and pacing

- **Push and pull.** The camera keeps moving: a pull back on the opening word, a fast push into the pill, a drift with the chips.
- **The pill arrives with its ripples.** It slides in from the right, the rings ripple outward once and settle, the number counts up three times.
- **Lines converge.** Lines draw in from both edges towards the tile over 1 second, dots run along them, then the chips rise into rows.
- **Blue flood.** A hard wipe to the blue page; the panel tilts in, the cursor moves and picks an option, a second panel slides beside it.
- **How the inspiration is timed** (15 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1 s | The big word on the crosshair grid, camera pulling back |
  | 1 to 3.5 s | The ripple pill slides in and counts up ("15,267+", "16,267+", "17,000+"); words slide in beside it |
  | 3.5 to 4.5 s | Camera pushes past; the app tile appears alone |
  | 4.5 to 8 s | Lines converge on the tile; question chips fill three rows below and drift |
  | 8 to 12 s | Blue page: a words line at the top, a tilted white panel, the cursor picks an option, a second panel with check boxes, Apply |
  | 12 to 15 s | White page: the closing sentence types out, key words in blue |

## Sound

I could not listen to the inspiration's audio. What is below comes from its loudness peaks matched to the frames, and the sounds in `sounds/` were picked by their descriptions and levels, not by ear.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as clear, confident and friendly, at a brisk pace.
- **Music:** one bright, modern electronic bed, no vocals. The inspiration has no sound, so the music and sounds were picked for its look. Use `sounds/music.ogg` unless I ask for a new one. About 12 LU under the voice.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`pop.ogg`, `type.ogg`, `whoosh.ogg`, `click.ogg`, `tick.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Pop | The pill arriving, the tile appearing, a panel landing | "A soft round drop pop, short" |
  | Type | Each word of the closing sentence arriving (not every letter) | "A tiny soft key tap" |
  | Whoosh | The fast pushes, the wipe to blue | "A short soft air swish" |
  | Click | The cursor picking an option, Apply | "A clean UI select click" |
  | Tick | Each counter step, the chips settling | "A light scroll tick" |

- **Mix:** voice normalised to about -16 LUFS. Pop about 20 dB under, type about 26 dB under, whoosh about 18 dB under, click about 22 dB under, tick about 24 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script at about 145 words a minute, 15 to 45 seconds: a one-word hook (shown on the grid), the big number, what the product connects or answers (the chips), one line per product panel, and the closing sentence with two or three key words. Keep every fact in the source. Under each line, note what is on screen. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1 to 4 seconds. For each shot give: the voice line, the page (white or blue), the main element (word, pill, tile, chips, panel, sentence), the camera move, the words on screen and which sounds land. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
6. **Frames.** Build every shot as an HTML page animated with JavaScript and render it frame by frame at 30 fps in headless Chrome (or start from `kit/ripple.py` for the ripple pill and counter in Python). Redraw my screenshots as clean light panels in HTML and CSS, tilted with CSS 3D.
7. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any word under 16 px, any blue that is not from the one blue family, ripples that band or step, chips that overlap words.
8. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
9. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one blue and lots of white.
- Do give the number its ripple pill.
- Do keep panels clean: one to three real labels, grey lines for the rest.
- Do type the closing sentence with key words in blue.
- Don't add photos, illustrations or 3D objects.
- Don't put a second colour next to the blue.
- Don't paste a full screenshot flat in the frame.
- Don't copy the inspiration's name, numbers or questions. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names, words or figures.
- The counter shows my real figure, spelled right, with the right separators.
- The ripples are smooth rings with no steps.
- The chips are readable on a phone or kept as pure texture (no misspelled words).
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
