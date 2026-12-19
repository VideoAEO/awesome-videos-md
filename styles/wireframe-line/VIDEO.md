# Wireframe Line video style

A quiet, technical film drawn in hairlines. Thin pale-blue and mint lines draw themselves into browser frames, boxes, triangles and circles on an off-white page, the camera glides across a sprawling blueprint of a website, and now and then one cell fills with a glowing cyan-to-violet gradient and lifts off the page. Halfway through, the page turns charcoal and the same lines glow. No people, no photos, few words. It suits a launch or explainer for a product that builds, structures or connects things.

> **Credit.** This style is inspired by [Introducing Webflow CMS](https://www.youtube.com/watch?v=w22rNRCoV7Y) by Webflow. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Promos and explainers for tools that build or organise something (websites, data, workflows, design systems, developer and no-code products), 45 to 90 seconds, often with no voice at all. |
| **Not good for** | Testimonials, faces, emotional stories, products that need real screenshots shown at full size, and fast social hooks: the look is calm and detailed, and wants a big screen. |
| **Best audience** | Designers, developers, product and marketing teams; technical buyers who like clean, precise, Swiss-feeling design. |
| **Pros** | Looks expensive with nothing but code: every line, box and gradient is drawn by Claude, so it needs no image tool and no screenshots. Works with music only. Easy to keep on brand with two accent colours. |
| **Cons** | Thin lines get lost on phones and in heavy compression, so it suits 16:9 better than shorts. Needs careful planning of the blueprint the camera travels over. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/wireframe-line
```

Then open and look at every image in `styles/wireframe-line/reference/` and pull a few frames from `styles/wireframe-line/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Every line, box, gradient tile and word | **Code: Python with Pillow and NumPy**, starting from `kit/wire.py` (or SVG with stroke animation rendered in headless Chrome for very long, complex blueprints) | Required, free |
| Product screens (promo only) | **Your own screenshots**, redrawn as line wireframes in code, never pasted in | Required for promo and product demo; explainer uses generic wireframes |
| Sound effects | The set in `sounds/`: draw, blip, glow, whoosh. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. No image tool is used: the look is all line work drawn in code.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Three to six screenshots of the product's main views, 1600 px wide or more (they are traced into wireframes, not shown), and a logo | Two brand accent colours for the gradient tile; the call to action |
| Product demo | A screenshot of every step in order, 1600 px wide or more, and a logo | A short screen recording, to copy the order of clicks |
| Explainer | None: the blueprint, boxes and shapes are generic wireframes drawn in code | A logo; a diagram or sketch of the idea |
| Thought leadership | None: the argument is told in diagrams that draw themselves (a few words at most) | A logo |

**General vibe (no screenshots):** every type except promo and product demo needs no screenshots: the style's own generic wireframes (browser frames, cards, shapes, grids, connector lines) stand in. Even for promo and demo my screenshots are traced into line drawings, never shown as pictures.

**Does not make:** testimonial (no faces, no quotes) or social short (hairlines and fine detail disappear on a phone in a few seconds). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (88 seconds, 16:9, 720p, with its own music and sound) | Watch it first, start to end: the line draw-ons and the camera glides are the style |
| `examples/keyframes/` | Six key frames: shapes drawing on, the blueprint wall, gradient rows lighting up, the dark tile wall, gradient tiles lifting, three devices in line | Check every still and shot you make against them |
| `reference/inspiration/` | Seventeen frames across the whole video | The target for line weight, colour, density and the light-to-dark switch |
| `reference/frames/` | Three frames with words or labels: a stacked label block, gradient tiles with small labels, a light device layout | The target for how small and how few the words are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, words, screens, footage, faces, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: wide blueprints, objects in a central band with lots of air. For 9:16 (1080x1920), stack the scene vertically and make lines 1.5 times thicker so they survive a phone; one object group per shot. For 4:5 (1080x1350), use the 16:9 layout cropped to the middle. Sizes below are for 1920x1080.
- **Light page.** Off-white `#F6F6F6`, flat. Lines in pale steel blue `#A9C6D3`, 2 to 3 px, with mint `#4FD9A6` for small highlights (a selected box, a map pin, a progress bar).
- **Dark page.** Charcoal `#1F1F1F` with lines in slate `#4A5560`; teal `#3EC6E8` and violet `#7B5CF0` connector lines glow faintly. The video switches to dark once, for the middle third, and back to light for the end.
- **Gradient tiles.** The only filled shapes: rounded cards (8 to 12 px corners) in a cyan `#3EC6E8` to violet `#7B5CF0` diagonal gradient, with a small white line icon (image, link, text "Abc", hash). They light up inside a wireframe, or lift out of it with a soft shadow.
- **Objects.** Browser frames, website layouts with grey text bars, cards, image placeholders (a box with an X or a mountain and sun), triangles, squares, circles, toolbars, a laptop, tablet and phone in outline, connector lines with small dots.
- **Colour count.** Two greys, mint, and the cyan-to-violet pair. If I said yes to a site's brand, its two accents replace cyan and violet; keep lines pale and thin.
- **End.** The devices settle into a light layout, then everything clears to the off-white page and my wordmark writes on in charcoal.
- **No photos, no people, no 3D.** Everything is line or flat gradient.

### On-screen type (set in code)

- **Font:** Inter (free). Labels Medium about 18 to 24 px in the line colour; the one or two bigger word blocks (a three-word stack in boxes, like "DATA / DRIVEN / DESIGN") Medium about 36 px, uppercase, letter-spaced 10 percent, each word in its own thin box.
- **How many words:** almost none. Two or three word blocks in a whole video, plus tiny labels on cards.
- **Arrive:** words type in letter by letter (about 20 a second) or draw their box first and fade in inside it.

## Motion and pacing

- **Lines draw on.** Every line, box and shape appears by drawing its stroke from one end (0.4 to 1 second), never by popping in. Groups draw in a stagger of 0.1 to 0.2 seconds.
- **The camera glides.** Slow, constant pans and pushes across a big blueprint, with parallax between two layers; a new area every 3 to 6 seconds. Pull far back once to show the whole web of boxes, then dive into one.
- **Gradient moments.** On a beat, a row of cells fills with the gradient from left to right (a sweep of light), or a tile lifts out, scales to about 110 percent and settles. These are the only fast moves.
- **Morphs.** A shape turns into the next: three shapes become three circles, a box splits into a grid, a wireframe becomes a device outline. Light-to-dark is a quick dissolve through a near-empty frame.
- **Close:** the three devices line up, fade to the light page, and the wordmark writes on and holds about 4 seconds.
- **How the inspiration is timed** (88 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 3 s | A dot, then a single box draws on and fills pale blue |
  | 3 to 7 s | A browser frame with a triangle, square and circle draws on |
  | 7 to 10 s | Pull back across a busy blueprint of cards, maps and charts |
  | 10 to 16 s | A grid of cells; rows light up in mint and blue gradients, left to right |
  | 16 to 24 s | Three circles morph, a settings panel draws on, the view dissolves into scattered text lines |
  | 24 to 38 s | Dark: a tile wall, an editor frame, a three-word label stack |
  | 39 to 47 s | Gradient tiles light up and lift out of the grid, settle into a card |
  | 47 to 56 s | Dark cards with image placeholders arrange into three layouts |
  | 56 to 67 s | Light again: the layouts become a tablet, laptop and phone |
  | 68 to 76 s | Dark connector lines and a list template, the last dark beat |
  | 77 to 88 s | Light device row, then the wordmark writes on |


## Sound

I could not listen to the inspiration's audio and could not transcribe it. Its loudness peaks fall every one to two seconds in step with the line and tile moves, and it reads as music with sound design rather than a voice-over.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. This style works with or without a voice. If there is one, direct it as calm, precise and unhurried, with long gaps; most of the meaning is in the drawings.
- **Music:** one airy, steady electronic bed with soft synths, no vocals. Use `sounds/music.ogg` (3 min 28 s) unless I ask for a new one. With a voice, about 16 LU under it; with no voice, it carries the video at about 8 LU under the effects' peaks.
- **Sound effects:** soft and technical, on the draw-ons and the gradient moments, about one every 1 to 2 seconds. Use the set in `sounds/` (`draw.ogg`, `blip.ogg`, `glow.ogg`, `whoosh.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Draw | A group of lines drawing on (trim to the draw time) | "A soft quick scrolling tick sequence, light and digital, one second" |
  | Blip | A cell or tile filling with the gradient | "A short clean rising digital blip, soft" |
  | Glow | A tile lifting out of the grid, a row of cells lighting up | "A gentle bright swell, short, airy" |
  | Whoosh | A big camera glide, the light-to-dark switch | "A soft airy swish, under half a second" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Draw about 26 dB under the voice, blip about 22 dB under, glow about 20 dB under, whoosh about 20 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write a short script at about 110 words a minute, or a no-voice outline of on-screen word blocks if I want music only: one promise, three to five ideas each tied to one drawing (a grid, a set of tiles, a device row), and a close. Keep every fact in the source. Under each line, note the drawing and whether that part is light or dark. Show it to me as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split it into scenes of 3 to 6 seconds and give each: the voice line or word block, the drawing, what draws on and in what order, the camera move, the gradient moment if any, light or dark, and which sound lands where. Save it as `storyboard.md`.
3. **Cost check.** Everything is drawn in code, so the only cost is the voice. Say so.
4. **Trace.** For a promo or demo, trace each of my screenshots into a line wireframe: boxes for panels, grey bars for text, X boxes for images, one gradient tile for the key feature. Compare it with `reference/frames/`.
5. **Sheet.** Build one frame per scene with `kit/wire.py`, put them on one sheet, numbered, with the line and the camera move under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings, if there is one. Put the gradient moments on the strongest words or the music's beats.
7. **Frames.** Render at 30 fps from `kit/wire.py`: draw-ons with `draw_on()`, gradient tiles with `gradient_tile()`, camera moves as one big canvas moved with sub-pixel `place()` so thin lines never shimmer. Draw at 2x and scale down if lines look jagged.
8. **Check frames.** Compare busy frames with `examples/keyframes/` and `reference/`. Fix any line that pops instead of drawing, any shimmer on a slow pan, any filled shape that is not a gradient tile, and any label too small to read at the video's size.
9. **Sound.** Place the effects from `sounds/` on the draw-ons and gradient moments, add the music, and mix. `sounds/README.md` gives the levels.
10. **Deliver.** One MP4 at the size I chose, 30 fps, H.264 at a high bitrate (fine lines suffer from compression), AAC audio. Tell me what it cost.

## Do's and don'ts

- Do draw every line on; nothing pops in.
- Do keep lines thin and pale and the page nearly empty around each group.
- Do save the gradient for a few key moments.
- Do switch to the dark page once, for the middle, and come back to light for the end.
- Don't add photos, people, 3D, drop shadows on lines or heavy colour fills.
- Don't fill the screen with words: two or three word blocks per video.
- Don't copy the inspiration's wordmark, labels or layouts. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names or screens.
- Lines stay sharp and still on every slow pan (no shimmer or crawling edges).
- Every line and shape draws on; nothing pops.
- Gradient tiles are the only filled shapes.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
