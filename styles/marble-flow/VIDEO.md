# Marble Flow video style

A calm, bright software launch film. Grain-textured coloured marbles roll along soft white paths across a pale grey world, and each one lands in the product: a marble becomes a teammate's avatar, a task bar, a date on a timeline. Clean product screens float in layers and the camera glides from one to the next without a single hard cut. Black and white photo cut-outs (a hand that points or pinches, a plant, a vase) and one loud collage of "chaos" (stickers, alerts, a climbing counter on a navy field) give it its texture. It suits a launch or product promo that tells one story: from noise to order.

## At a glance

| | |
|---|---|
| **Good for** | Software promos and launch films, product demos that tour several views of an app (list, board, calendar, timeline), explainers about how a team or workflow should run, 45 to 90 seconds. |
| **Not good for** | Thought leadership, testimonials and anything with faces, a single talking point, fast-cut social hooks under about 20 seconds. It needs room for the camera to travel. |
| **Best audience** | Buyers of team and work software: managers, operations, marketing and creative teams. Polished, friendly, brand-film taste. |
| **Pros** | Looks like a big-brand launch film. No hard cuts, so it feels effortless and expensive. The product's own screens stay the hero. Mostly built in code, so changes are cheap. |
| **Cons** | The continuous camera takes careful planning (every scene must flow into the next). Product screens have to be redrawn simply, not pasted in as screenshots. Photo cut-outs need an image tool for the best result. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/marble-flow
```

Then open and look at every image in `styles/marble-flow/reference/` and pull a few frames from `styles/marble-flow/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/marble-flow/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Product screens and every word | **Code: HTML and CSS in headless Chrome** (Playwright or Puppeteer), redrawing my screens as clean, simplified views with sharp text and CSS 3D tilt | Required, free |
| Marbles, paths, collage and compositing | **Code: Python with Pillow and NumPy**, starting from `kit/marble.py` | Required, free |
| Illustrations and photo cut-outs | **OpenArt** (or a similar image generator; the example used Nano Banana 2), for the illustrated stickers in the chaos collage, the painted marbles, and the black and white photo cut-outs: hands that point, tap or hold a phone, a plant, a vase | Drawn in code as flat grey silhouettes. The video loses the tactile photo-collage contrast that makes the style warm |
| The closing fly-over | **Blender**, for the low camera flight across a landscape of white UI slabs toward the sun (an exact, long camera path over a model) | A 2.5D perspective move in code: slabs as tilted planes. Less depth, still reads |
| Sound effects | The set in `sounds/`: pop, check, click, paper, whoosh. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product screenshots: one per product view shown, four to eight in all (for example list, board, calendar, timeline, a file preview, the mobile app), PNG at least 1600 px wide. A logo (SVG or transparent PNG) | Brand colours (up to five, they become the marbles); the main call to action for the end card ("Try it free") |
| Product demo | A screenshot of every step shown, in order, PNG at least 1600 px wide, and a logo | A screen recording of the flow, to copy the real order of clicks |
| Explainer | None. Screens are generic, unbranded views built in code (task rows, a board, a timeline) | My own screenshots if I want to show my product; a logo |
| Social short | None in the general vibe. For my own product: two or three screenshots, 1600 px wide | Logo |

**General vibe (no screenshots):** explainer and social short need no screenshots: the task list, board, calendar and timeline are plain, unbranded views drawn in code with made-up task names. A promo or product demo always needs my real screenshots, which are redrawn as simplified views (same layout, same colours, greyed placeholder text), never pasted in flat.

**Does not make:** thought leadership (the style tells a product story with objects and screens, not an argument in words) or testimonial (no faces, no quotes on screen). Suggest a style from `styles/index.md` that does.

## Reference images

This style's example was made with this prompt. Nothing from the video that first inspired the style is kept here.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The example video (16.4 seconds, 16:9, 1920x1080, with voice, sound effects and music) for a made-up product | Watch it first, start to end. It is the source of truth for the continuous camera and how one scene turns into the next |
| `examples/keyframes/` | One frame per scene: the sticker collage on the navy bubble, the push in, the marbles on the ledge with the photo hand, the marbles landed in the plan, the week timeline with the hand tapping a bar, the end card | Check every still and shot you make against them |
| `reference/frames/` | Five finished frames | The target for colours, type size, placeholder lines, how little text there is, and the grey stage |
| `reference/stills/` | The images made with OpenArt for the example, cut out: sixteen illustrated collage stickers, a black and white photo hand, five painted marbles | Give two of them to the image tool as a style reference for new ones, and compare each new image with them |
| `examples/storyboard.jpg` | The storyboard sheet the example was built from | The target for what a storyboard sheet looks like |
| `kit/` | The code that drew and rendered the example (`mf.py`, `render.py`) | Start from it rather than writing the renderer from scratch |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

## Look

- **Frame.** The size I chose in stage 1. The style is made for 16:9, 1920x1080: wide stages, screens floating left and right of centre, paths running across the frame. For 9:16 (1080x1920), stack the scene vertically: paths run top to bottom, one product view at a time fills about 80 percent of the width, the sun sits in the top third. For 4:5 (1080x1350), use the 16:9 layout cropped to the middle, with product views at about 85 percent of the width. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** A pale, cool grey `#EBECF0`, never pure white, with a very fine grain. A lighter floor band in the lower fifth when there is a horizon. Far away, soft blocks of a city or room in `#E0E4E8`, blurred, for depth. One big pure white sun disc `#FFFFFF` (about 20 to 25 percent of the frame height across) floats in the sky or sits half sunk into the horizon like a dome.
- **Marbles.** The heroes. Balls about 40 to 70 px across, in five colours: yellow `#F1C51F`, coral `#E8445F`, teal `#3ED3A9`, violet `#6A5AE0`, blue `#2D9CDB`. They are flat and matte with a painted grain texture and a faint darker edge, like gouache dots or paper, never glossy 3D spheres. Some carry a black and white photo fragment inside (a texture of feathers, a hand, a leaf). Each marble stands for a person or a piece of work and keeps its colour the whole video. If I said yes to a site's brand, its colours replace these five; keep five distinct, saturated colours.
- **Paths.** Thick, soft white tracks (about 24 to 32 px) with a faint grey shadow under them, drawn on just ahead of a marble. They arc, branch, fan out like a fountain and later become ribbons, timeline lines and dependency arrows.
- **Photo cut-outs.** Black and white photos cut out cleanly: a hand pointing, pinching or holding a phone, a potted plant, vases, a small human figure at a desk. Mid-grey, soft contrast, no colour, often with one flat colour shape behind (a violet circle). Hands enter from the frame edge, do one thing and leave.
- **The chaos collage.** Once, near the start: a navy field `#0B1628` masked to a sharp shape (an inverted triangle, a starburst) stuffed with bright stickers: speech bubbles full of "!!!!", a spreadsheet with red cells, starburst badges, a paper clip, urgent little labels, a counter of unread updates ticking up, a photo cut-out object tinted yellow. It is the only crowded, dark, loud thing in the video, and it is the "before".
- **Product screens.** My product's views redrawn simply on white cards with 8 to 12 px corners and a soft shadow: a list, a board of cards with photo thumbnails, a calendar, a timeline with bars, an inbox with a comment thread, a file preview, a phone. Most text is replaced by grey placeholder lines; only one to three labels per view are real words. Bars and avatars are the marble colours. A small blue date flag marks "today" on timelines.
- **Words.** Almost none outside the screens. No captions, no headline type over the stage. Words live inside the product (task names, a comment being typed, a status pill) and on the end card.
- **End card.** Grey stage, the marbles regroup into my logo or sit beside my wordmark, centred; one pill button under it with a check circle and the call to action.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts) for everything inside the screens. If I said yes to a site's brand and its UI font is free, use that instead.
- **Sizes (1920x1080):** view titles about 22 px SemiBold `#1E1F21`; task labels about 26 to 30 px Regular `#3A3D42`; meta text (dates, column heads, status pills) about 14 to 16 px; floating card titles about 36 to 44 px Regular.
- **Placeholder lines:** rounded grey bars `#D6D9DE`, 8 to 10 px tall, for every line that isn't one of the few real labels.
- **Typing:** a comment or task name types in letter by letter at about 18 characters a second, with a thin caret.
- **End card line:** about 18 px Medium inside the pill.

## Motion and pacing

- **One continuous camera, no hard cuts.** Every scene turns into the next: the camera pans, tilts, pushes or pulls out, or an object becomes the next scene (a card flies in and grows into the screen, a burst flattens into a horizon, a marble's path becomes a task row, cards stack into an app tile). A new scene every 3 to 5 seconds; the camera is never still.
- **How the example is timed** (16.4 seconds, one camera move from start to end; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2.7 s | Illustrated stickers slap onto a navy speech bubble one by one, a white "27 drafts waiting" label lands; slow push in |
  | 2.7 to 5.6 s | Push in further: three stickers spring forward, one on each spoken word |
  | 5.6 to 6.4 s | The whole collage spins and shrinks into the white sun; the camera pulls back to a calm grey stage |
  | 6.0 to 6.6 s | Five marbles pop onto a short white ledge; a black and white photo hand slides in and flicks them |
  | 6.6 to 8.6 s | The marbles roll off the ledge and ride white arcs that draw on just ahead of them; the camera tilts down with them into a plan; each lands as a row's avatar with a squash, and the row ticks done |
  | 8.9 to 10.3 s | The camera glides right and pulls out as the plan widens into a week: day columns fade in, each marble rolls along its row and pulls a coloured bar behind it |
  | 10.0 s | A blue "Today" flag drops in with a line down the plan |
  | 10.4 to 11.3 s | The photo hand slides in and taps the last bar; its row ticks done |
  | 11.7 to 13.0 s | The plan fades; the marbles hop out in arcs and form the logo ring; the wordmark slides in, then the pill |
  | 13.0 to 16.4 s | Hold on the end card while the ring turns slowly |

- **Marbles move with weight.** They roll (spinning texture), arc and drop; on landing they squash about 10 percent and settle in 0.2 seconds. A path draws on 0.1 to 0.2 seconds ahead of the marble.
- **Things arrive with a spring:** cards, tiles and badges scale from 0 to 105 to 100 percent in about 0.3 seconds. Stickers slap on with a slight rotation.
- **Screens float in layers.** Views sit on two or three depths and move at different speeds as the camera pans (parallax). Some tilt a few degrees in 3D, never more than about 15.
- **Hands:** slide in from a frame edge in about 0.4 seconds, act (point, pinch, tap, hold), and slide out.
- **Counters tick** up steadily; a gauge fills as its number counts.
- **Close:** the logo builds from the marbles in about a second and holds with the pill for about 4 seconds.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. The example video uses the library voice "Instructional Marina - Warm & clear" (voice ID `W3Rk2MrllOWWYVX9H2B1`), a warm female voice; it suits this style just as well. Direct it as calm and friendly, unhurried, a little wry about the chaos part. Get word-level timings with it. Leave room: the camera and the sound carry this style, so the script is short and there are gaps between lines.
- **Music:** one bright, optimistic electronic bed with a steady beat, no vocals, about 130 beats a minute. Use `sounds/music.ogg` (74 seconds, loopable) unless I ask for a new one. It sits high in this style: about 10 LU under the voice, ducked a little when the voice speaks, and the scene changes land on its beats.
- **Sound effects:** many small, soft sounds, about one every 0.5 to 2 seconds in the busy parts. Use the set in `sounds/` (`pop.ogg`, `check.ogg`, `click.ogg`, `paper.ogg`, `whoosh.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Pop | A marble landing or bouncing, a badge or tile springing in | "A soft round wooden pop, short, like a marble dropping onto felt" |
  | Check | A task ticking done, a comment sent | "A short bright two-note confirmation chime, gentle, digital" |
  | Click | A hand tapping a tile or a phone, a button press | "A tiny soft click, very short, dry" |
  | Paper | Stickers slapping onto the chaos collage, a card landing on a pile | "A quick paper slap and rustle, very short" |
  | Whoosh | Each big camera glide, the burst, ribbons swooping, the fly-over | "A smooth airy whoosh, half a second, soft attack" |

  Put each effect's loudest point exactly on the frame where the marble lands, the tick appears or the hand touches.
- **Mix:** voice normalised to about -16 LUFS. Pop about 20 dB under the voice, check about 18 dB under, click about 22 dB under, paper about 18 dB under, whoosh about 16 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 120 to 135 words a minute (slower than most styles, with room to breathe), built as one arc: the chaos of work today (one or two lines), the turn ("there's a better way"), then one line per thing the product does, each tied to one view, then the call to action. Keep every fact in the source. Under each line, note in a few words what the camera shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into scenes of 3 to 5 seconds and give each one: the voice line, what is on screen, the marbles (which colour is whom), how this scene turns into the next (pan, push, pull out, or which object becomes the next scene), the words inside the screen, and which sound lands where. Every scene must name its transition into the next one; a cut is not allowed. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. With an image tool, each photo cut-out is one image (usually four to eight in a video); the closing fly-over in Blender is a render of about 3 seconds. Look up the current credit cost, tell me the total, and offer the free route if it is high.
4. **Cut-outs.** Generate each photo cut-out on a plain white background, then cut it out (keep the alpha channel). Give two of the images in `reference/stills/` to the image tool as a style reference. Use this prompt, changing only the subject:

   > Black and white studio photograph of [SUBJECT, e.g. a hand pinching between thumb and finger, side view], soft even light, mid-grey tones, gentle contrast, cleanly isolated on a plain white background, editorial collage cut-out look. No text, no letters, no logos, no colour.

   For the chaos collage, generate the stickers as one or two sheets of eight and cut them apart (`kit/cutout.py`):

   > A sheet of eight separate flat illustrated stickers, spaced far apart in a loose grid on a pure flat white background, none touching or overlapping: [EIGHT OBJECTS THAT STAND FOR THE MESS, e.g. a sticky note with scribbles, an alarm clock, a megaphone]. Flat 2D editorial collage illustration, matte gouache and risograph grain texture, bold saturated colours [THE FIVE MARBLE COLOURS AS HEX], with small dark navy details. Each sticker has a thin white die-cut border. No text, no letters, no numbers, no logos.

   Regenerate any that has colour (photos only), a busy background, a cartoon look or text.
5. **Screens.** Redraw each of my screenshots as a simplified view in HTML and CSS at the video's size: same layout and colours, only one to three real labels, grey placeholder lines for the rest, marble-coloured avatars and bars. Compare each with `reference/frames/`.
6. **Sheet.** Build one frame per scene (stage, marbles, paths, cut-outs, screens, words), put them on one sheet, numbered, with the voice line and the transition under each, and two frames from `reference/frames/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each scene starts and each marble lands, and nudge them onto the nearest beat of the music.
8. **Frames.** Build the video as one continuous camera move at 30 fps. Start from `kit/mf.py` (the example) or `kit/marble.py` (stage, marbles, paths, task rows, sun). No shaking: draw every screen, text, path and shape once per frame in world space at a fixed scale (2x is plenty), then move and scale that layer onto the screen with one smooth transform; never redraw text at a new font size as the camera zooms. Place every cut-out and marble at sub-pixel positions with a smooth transform, never rounded to whole pixels (`world_layer` and `put` in `kit/mf.py` do both). Add light motion blur (several sub-frames per frame) for the fast moves. Render the product views as transparent layers from HTML and composite them in Python with parallax. Animate every transition the storyboard names; never cut. Render the fly-over in Blender if you have it, else as tilted planes in code.
9. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any text that is cut off or too small to read, anything that shakes or shimmers as the camera moves (step through a zoom frame by frame), any marble that looks glossy or 3D, any stage that went white or dark, and any hard cut.
10. **Sound.** Place the effects from `sounds/` on the landing, tick, tap and glide times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage pale cool grey and nearly empty, with lots of air.
- Do let marbles tell the story: each one is a person or a piece of work and keeps its colour.
- Do turn every scene into the next with a camera move or a morph. No hard cuts.
- Do keep the chaos collage to one moment near the start; everything after is calm.
- Do redraw screens simply, with grey placeholder lines.
- Don't use glossy 3D balls, gradients on the stage, dark backgrounds (except the navy chaos) or neon glow.
- Don't put captions or headline type over the stage.
- Don't paste real screenshots in flat, full frame.
- Don't let anything shake: text and shapes are drawn once at a fixed scale and moved smoothly.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/marble-flow/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`.
- There is no hard cut anywhere: step through every scene change.
- Every marble is matte and textured, and keeps its colour from start to end.
- Every on-screen word is spelled right, and typed words finish before the camera moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
