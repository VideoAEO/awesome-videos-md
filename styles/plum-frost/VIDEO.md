# Plum Frost video style

A fast AI-product promo that swings between two worlds: a deep plum-purple stage where huge glowing words and neon rings live, and a pale icy blue stage where frosted glass cards, an "Ask AI" bar and a sparkle button float at an angle. Words light up in hot magenta, a counter spins inside concentric neon rings, layered website screens fly past in glass, a phrase multiplies into a drifting word cloud, and it lands on a calm icy end card with a star mark. It suits an AI feature or agency launch.

> **Credit.** This style is inspired by a promo by lolkiy. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | AI product and feature launches, SaaS and agency promos (20 to 45 seconds), product demos that show a prompt box and a result, social shorts with a bold promise. |
| **Not good for** | Testimonials, quiet thought leadership and long tutorials. Brands that can't carry purple and magenta. |
| **Best audience** | Buyers of AI tools and SaaS: founders, marketers, agencies, early adopters. Bold, futuristic, slightly glossy taste. |
| **Pros** | Two looks in one video keep it lively. The prompt bar and sparkle button say "AI" at a glance. Fully built in code around my screenshots. |
| **Cons** | Busy: easy to overdo. Needs good screenshots for the glass stack in a promo. Purple and magenta can clash with some brand colours. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/plum-frost
```

Then open and look at every image in `styles/plum-frost/reference/` and pull a few frames from `styles/plum-frost/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Every word, number, card and UI piece | **Code: HTML and CSS in headless Chrome** (Playwright or Puppeteer), or Python with Pillow | Required, free |
| Glows, rings and word cloud | **Code: Python with Pillow and NumPy**, starting from `kit/plum.py` (purple stage, glowing type, neon rings, icy stage) | Required, free |
| Glass cards and website stack | **Code**: my screenshots on frosted glass cards with CSS 3D tilt and depth blur | A generic glass card in code for general vibe |
| Sound effects | The set in `sounds/`: whoosh, click, sparkle, rise, type. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo (short), social short, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | A logo (SVG or transparent PNG) and three to six screenshots of the product or site, 1600 px wide or more (one per glass card in the stack) | Brand colours; the real number for the ring counter; one sentence the "Ask AI" bar answers |
| Product demo | A screenshot of the prompt box, of the result, and of each step between (1600 px wide+), and a logo | A screen recording |
| Social short | None in general vibe | A logo; one screenshot |
| Explainer | None in general vibe | Own screenshots; a logo |

**General vibe (no screenshots):** Social short and explainer need no screenshots: the glass cards show generic, unbranded layouts built in code (a headline bar, two lines, a chart, a round dial). Promo and product demo always need my real screenshots.

**Does not make:** testimonial (no faces or quotes) and thought leadership (too fast and product-led for an argument). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (26 second promo, 16:9, 736x414, 60 fps, with its own music and sound) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six key frames, one per scene: huge glowing letters (0.5 s), the phrase with a sparkle on the key word (5.0 s), the sparkle button and glass answer card (7.5 s), the word cloud on ice (11.0 s), neon rings with the counter (14.5 s), the glass stack of website screens (17.0 s) | Check every still and shot you make against them |
| `reference/inspiration/` | 17 frames across the whole video, named by their time in seconds | The target for colours, shapes, light and layout |
| `reference/frames/` | 5 frames with words on screen | The target for type: size, weight, placement and how few words there are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to someone else: never use its logo, wordmark, names, words, figures, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** Made for 16:9, 1920x1080. For 9:16 (1080x1920) centre everything, stack glass cards vertically and let the word cloud run in tall columns. For 4:5 (1080x1350) keep the 16:9 layout at about 85 percent scale. Sizes below are for 1920x1080; scale them to the short side.
- **Plum stage.** Deep purple, `#1A075B` at the edges to `#460094` in a soft glow behind the subject, with a faint lighter haze. Huge white and magenta words glow on it.
- **Ice stage.** Pale icy blue `#E1F5FE` to `#D7EBF4`, flat and soft, with frosted white glass cards (16 px corners, hairline white rim, soft blue shadow) floating tilted at 10 to 20 degrees.
- **Magenta and violet.** Hot magenta `#E218EB` for key words and the sparkle button, violet `#B6AEF6` for glass tints, indigo-blue `#3A3FD8` for words on the ice stage.
- **Neon rings.** Four to six concentric glowing rings in magenta and violet, a counting number in the middle in white.
- **Sparkle button.** A round magenta-to-violet button (about 90 px) with a white four-point sparkle, glowing. A pill-shaped "Generate" style button in violet glass with a sparkle icon.
- **Prompt bar.** A white glass bar with a small sparkle and a short label, a thin line under it, tilted in 3D.
- **Glass stack.** Three to five website or app screens on dark glass cards stacked in depth on the plum stage, headlines in white, one card sharp and the rest blurred.
- **End card.** Ice stage, a blue four-point star and the product name in `#3A3FD8`, centred, small.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Poppins (free, Google Fonts), Medium for big words, Regular for UI. If I said yes to a site's brand and its font is free, use that.
- **Huge opening letters:** about 900 px, cropped by the frame, then a cut to the whole phrase at about 48 px.
- **Key words:** magenta `#E218EB` with a glow, about 56 px; plain words white about 48 px.
- **Ice stage words:** `#3A3FD8`, 28 to 48 px. **Word cloud:** the same phrase repeated at 14 to 40 px with depth blur.
- **Arrival:** words slide in from a blur one by one; the typed line in the prompt bar types at about 25 characters a second.

## Motion and pacing

- **Swing between stages.** About every 2 to 4 seconds the video swaps between plum and ice, through a fast push, a flare or a white flash.
- **Tilted glass, moving camera.** Glass cards and bars always sit at an angle and the camera slides along them diagonally.
- **Pulse on the beat.** In the inspiration the loudness peaks come about every 1.2 to 1.6 seconds; land each new element on one.
- **Rings count.** The neon rings pulse outward while the number in the middle counts up in three steps.
- **How the inspiration is timed** (26 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1 s | Huge glowing letters fill the frame, cropped, then pull back |
  | 1 to 5.5 s | Plum stage: a phrase builds word by word, the second line in magenta; a short line with a sparkle on the key word |
  | 5.5 to 9 s | Ice stage: a tilted "Ask AI" bar, a magenta sparkle button, a violet glass answer card, a "Generate" button |
  | 9.5 to 10 s | A magenta four-point flare on plum |
  | 10 to 13 s | Ice stage: one phrase repeated in a drifting word cloud, one copy sharp in the middle |
  | 13.5 to 16 s | Plum: one big word, then neon rings with a counter climbing |
  | 16 to 19.5 s | A glass stack of website screens flies past; a typed word in magenta among floating screens |
  | 19.5 to 22 s | Ice stage: a dial card and chart cards float up |
  | 22 to 26 s | End card: a blue star and the product name on ice |

## Sound

I could not listen to the inspiration's audio. What is below comes from its loudness peaks matched to the frames, and the sounds in `sounds/` were picked by their descriptions and levels, not by ear.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as upbeat and confident, with energy but not shouting.
- **Music:** one driving synth bed with a clear pulse, no vocals. Use `sounds/music.ogg` unless I ask for a new one. It sits fairly high, about 10 LU under the voice.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`whoosh.ogg`, `click.ogg`, `sparkle.ogg`, `rise.ogg`, `type.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | Each swap between plum and ice, the glass stack flying past | "A short soft air swish" |
  | Click | The sparkle button and "Generate" being pressed | "A clean UI switch click" |
  | Sparkle | A sparkle icon appearing, the flare, the end star | "A small bright glass chime" |
  | Rise | The rings pulsing out, a card rising into place | "A short upward UI swoop" |
  | Type | Words typing in the prompt bar and the typed word (one per word, not per letter) | "A tiny soft key tap" |

- **Mix:** voice normalised to about -16 LUFS. Whoosh about 18 dB under, click about 22 dB under, sparkle about 22 dB under, rise about 20 dB under, type about 26 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script at about 140 words a minute, 20 to 45 seconds: a bold promise in five words or fewer (the opening letters), what AI does for the viewer, one line for the prompt and answer, one line for proof (the counter), one line per screen in the stack, and the name. Keep every fact in the source. Mark the key word of each line (it goes magenta). Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1.5 to 4 seconds and mark each one plum or ice, alternating. For each: the voice line, the words and key word, the main element (letters, bar, button, word cloud, rings, glass stack, cards), the camera move, the transition and which sound lands. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
6. **Frames.** Build every frame at 30 fps: the plum stage, glows and rings in Python from `kit/plum.py`; glass cards, bars, buttons and the website stack in HTML and CSS rendered in headless Chrome and composited as transparent layers with depth blur.
7. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any magenta word on the ice stage, any word that is soft after it settles, screenshots that look pasted in flat, more than two glass cards sharp at once.
8. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
9. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do alternate plum and ice.
- Do put one key word per line in glowing magenta.
- Do tilt every glass card and bar.
- Do end calm on the ice stage.
- Don't use magenta on the ice stage except buttons.
- Don't put more than one sharp glass card in a busy shot.
- Don't use photos or 3D renders.
- Don't copy the inspiration's words, screens or name. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names, words or figures.
- Every swap between stages has a move (push, flare or flash), never a plain cut.
- The counter shows my real figure.
- Typed text in the prompt bar is spelled right.
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
