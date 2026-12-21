# Icon Deck video style

A confident fintech-style launch film in two worlds. On a deep plum stage, chunky rounded icon tiles with a visible thick edge fan out, flip and spin into rings while one bold white headline sits above them. Then the camera drops into a pale blush room where the product's screens play inside a tablet with a thick plum frame, a short feature title over the top. Tiles carry the ideas; the tablet carries the proof. It suits a feature-by-feature product launch.

## At a glance

| | |
|---|---|
| **Good for** | Software launches and promos that walk through four to eight features one by one, product demos of a web app, explainers built around a few concrete icons, 60 to 150 seconds. |
| **Not good for** | Thought leadership, testimonials, faces, vertical shorts under 20 seconds (the tile moments need a little room), and anything without a product to show. |
| **Best audience** | Buyers of finance, HR, operations and admin software: finance teams, founders, office and operations managers. A corporate, trustworthy, big-brand taste. |
| **Pros** | Looks like a big-brand launch film. The two-world rhythm (plum tiles, then the blush tablet) makes long feature lists easy to follow. The real product stays the hero. Tiles and type are cheap to change in code. |
| **Cons** | Needs real screen recordings of every feature for a promo. The extruded 3D tiles look best modelled in Blender; code tiles are flatter. Long videos need many recordings. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/icon-deck
```

Then open and look at every image in `styles/icon-deck/reference/` and pull a few frames from `styles/icon-deck/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/icon-deck/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Product screens | **Your own screen recordings** (best) or screenshots, played inside the tablet frame | Required for promo and product demo. Explainer: generic light screens built in code |
| Icon tiles | **Blender**, for the chunky tiles with a real extruded edge, soft studio light and true 3D spins and flips (one model, many glyphs, exact camera paths) | Drawn in code with `kit/tiles.py` (`tile()`): a fake extruded edge and a soft shadow. Flips become 2D squashes; still reads, less depth |
| Every word, the tablet frame, the rings and paths | **Code: Python with Pillow and NumPy**, starting from `kit/tiles.py` | Required, free |
| Sound effects | The set in `sounds/`: flip, whoosh, click, chime. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Screen recordings of each feature shown (one per feature section, four to eight in all), 1920x1080 or larger, light mode, slow cursor; or screenshots at least 1600 px wide. A logo (SVG or transparent PNG) and one main brand colour | A second brand colour for the tile faces; the call to action for the end card |
| Product demo | A screen recording of the whole flow, or a screenshot of every step in order, 1600 px wide or more, and a logo | A list of the clicks, so the cursor beats land right |
| Explainer | None in the general vibe: four to eight ideas, each with one simple icon (described in words) | My own screenshots to show my product; a logo |
| Social short | None in the general vibe. For my own product: two or three screenshots, 1080 px wide or more | Logo |

**General vibe (no screenshots):** explainer and social short need no screenshots: the tablet shows plain, unbranded light screens built in code (a form, a table, a chart, a list) with made-up labels, and the tile scenes carry the ideas. A promo or product demo always needs my real screens.

**Does not make:** thought leadership (the look is built around icons and a product, not an argument in words) and testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with CSS 3D tiles, our own words and a made-up product). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (25 s, 16:9, with music and sounds) | Watch it first. Pull a frame every fifth of a second around each move to see the tile turns, the push into a tile and the pace |
| `examples/keyframes/` | Six frames from it, one per move | Check every still and shot against them: the plum stage, the tile edges and light, the blush room, the tablet frame, the headline size |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and product are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: one headline centred in the upper third, tiles in the lower half, the tablet centred and cropped by the bottom edge. For 9:16 (1080x1920), the headline sits at about 25 percent height, tiles stack in a column or a tight ring, and the tablet turns into a phone-shaped frame filling about 85 percent of the width. For 4:5 (1080x1350), use the 16:9 layout with the tablet at about 90 percent of the width. Sizes below are for 1920x1080; scale them to the short side.
- **World one, the plum stage.** A deep aubergine `#4E273C`, flat, with a slightly darker vignette `#3C192A` at the edges. No texture, no gradients beyond the vignette.
- **Tiles.** The hero objects: rounded squares (corner radius about a fifth of the side) about 160 to 240 px across with a thick visible side edge, as if cut from a block, lit softly from the top left with a gentle sheen and a soft drop shadow. Faces are either sunflower yellow `#F8BB25` with a plum glyph, or dark plum `#3C192A` with a yellow glyph. One simple glyph each (a dollar coin, a plane, a receipt, a card, a check, a globe). Tiles appear in rows, arcs, fans, stacks and rings of up to twelve.
- **World two, the blush room.** A very pale pink-grey `#F2EDF1` fading to white, with a soft floor shadow. The product plays inside a tablet with a thick plum frame `#4E273C` (about 20 px, corners about 44 px) and a deeper top bar, tilted a few degrees at times. One short feature title above it.
- **Colour count.** Plum, yellow, white and the blush: four colours plus the product's own. If I said yes to a site's brand, my main colour replaces the plum and my accent replaces the yellow; keep one dark and one bright.
- **End.** The tiles stack and fold into one big tile (my logo mark), which flips to a full-screen yellow card with my wordmark in plum.
- **Words are never drawn by the image model.** Every word is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** a rounded geometric sans, bold. Use Plus Jakarta Sans (free, Google Fonts), the closest free match to the style's face; Poppins SemiBold or Inter Bold also work. If I said yes to a site's brand and its font is free, use that.
- **Plum headlines:** about 72 px Bold white, centred, one or two lines, at most eight words, in the upper third.
- **Feature titles over the tablet:** about 40 px SemiBold `#2A1520`, centred, one line, about 60 px above the tablet.
- **Arrive and leave:** headlines fade and rise about 20 px in 0.4 s and leave upward with a short motion blur in about 0.2 s; feature titles fade in as the tablet settles. Never word by word.

## Motion and pacing

- **Two worlds take turns.** A plum tile scene (3 to 6 s) introduces each feature group; the blush tablet scene (8 to 15 s) shows it working. Average shot about 4 seconds; the camera always drifts slowly.
- **Tiles move with weight.** They fan out from a stack like a deck of cards (the fan opens in about 0.6 s), spring into place (0 to 105 to 100 percent in about 0.35 s), slide into an arc that rolls in like a turning wheel and settles in about 1.5 s, turn over to show a new glyph, orbit in a ring (about 6 degrees a second), or one tile grows and flips to become the tablet. Each move overlaps the next by 0.1 to 0.2 s.
- **The bridge.** To go from plum to blush, push into one tile until its face fills the frame and becomes the tablet's screen, or let the tablet tilt and turn edge-on into a tile. Never a plain cut between the worlds.
- **Inside the tablet** the screen recording plays at real speed; the camera pushes in slowly toward the field being filled in and pulls back when the step ends. Fields, toggles and totals update on the click.
- **Close:** about 8 seconds: a ring of tiles, the closing headline framed by tiles, a wordmark on plum, the stack folding into one tile, the yellow wordmark card.
- **How it is timed** (153 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2 s | The logo tile sits alone on plum and turns |
  | 2 to 6 s | First headline rises in |
  | 6 to 12 s | The tile breaks into a fanned deck; tiles scatter into a low arc under the second headline; one tile turns over |
  | 12 to 28 s | Push into the tablet on blush: an expense form fills in, a receipt scans, a map appears; feature title above |
  | 28 to 30 s | The tablet turns edge-on into a tile; back to plum |
  | 30 to 133 s | The same rhythm for each feature: tile scene, then tablet scene (cards, travel booking, purchasing, integrations) |
  | 134 to 143 s | A ring of twelve tiles turns; the closing headline framed by large tiles |
  | 143 to 153 s | Product wordmark; the tiles fold into one logo tile; yellow wordmark card |

## Sound

Target sound (loudness and every sound hit, matched to the frames): a voice-over runs most of the way over a funky music bed, mastered at about -17.7 LUFS. It has about 145 short effects in 153 seconds (about 57 a minute): mostly tiny high ticks on tile landings, turnovers and cursor clicks, about 12 dB over the music bed, with soft swishes on fans and on each push between the worlds. Tile scenes are about twice as dense as tablet scenes.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. Direct it as confident and friendly, a little brisk, like a product launch. One short sentence per feature, with a pause while each tile scene lands.
- **Music:** one upbeat, funky, modern bed with a clear groove, no vocals. Use `sounds/music.ogg` (2 min 55 s) unless I ask for a new one. It sits about 14 LU under the voice, ducked a little while the voice speaks, and the tile moves land on its beats.
- **Sound effects:** frequent and light: a soft tick or card sound on almost every tile move and click (the style has a sound moment every 0.6 to 1 second through the tile scenes). Use the set in `sounds/` (`flip.ogg`, `whoosh.ogg`, `click.ogg`, `chime.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Flip | A tile landing, turning over or springing into a ring | "A short wooden card flip, crisp, close" |
  | Whoosh | Each bridge between plum and blush, a fan of tiles opening | "A quick soft air swish, under half a second" |
  | Click | A cursor click inside the tablet, a toggle | "A tiny dry UI click" |
  | Chime | A total updating, a payment or sync finishing, the final logo tile | "A short bright clink of stacked coins" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Flip about 20 dB under the voice, whoosh about 18 dB under, click about 22 dB under, chime about 16 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 140 words a minute: a one-line promise, then one section per feature (a plum headline of up to eight words, then one or two sentences while the tablet shows it), then the closing promise and the call to action. Keep every fact in the source. Under each section note the tile glyphs and the screen it shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into alternating tile scenes and tablet scenes, and give each: the voice line, the headline or feature title, the tiles and their glyphs (or the screen recording and the moment to push in on), how it bridges to the next scene, and which sound lands where. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use. With Blender, the tile model is made once and each tile scene is a short render; without it, `kit/tiles.py` draws them for free. Tell me the total and offer the free route if it is high.
4. **Tiles.** Model one rounded, extruded tile in Blender (bevelled edges, soft area light from the top left, a plum floor catching the shadow) and swap the glyph per tile; or draw them with `tile()` in `kit/tiles.py`. Compare them with `examples/keyframes/`.
5. **Sheet.** Build one frame per scene, put them on one sheet, numbered, with the voice line and the bridge under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings (or take timings from my recording with Whisper). Line the tile moves up with the beats of the music.
7. **Frames.** Render at 30 fps. Tile scenes from Blender or `kit/tiles.py`; tablet scenes by placing my recordings inside `tablet()` on the blush stage, with slow push-ins. Every bridge between worlds is a push into a tile or a tablet turning into one.
8. **Check frames.** Render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any headline over eight words, any tile that lost its edge, any screen text too small to read, and any plain cut between plum and blush.
9. **Sound.** Place the effects from `sounds/` on the tile landings, clicks and bridges, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do alternate the two worlds: tiles to introduce, tablet to prove.
- Do keep one headline on screen at a time, eight words at most.
- Do give every tile the same thick edge, light and corner radius.
- Do bridge plum and blush with a push into a tile or a tablet turning; never a plain cut.
- Don't put more than one sentence of text over the tablet.
- Don't use glossy plastic, gradients on the plum stage, outlines or flat icons without an edge.
- Don't copy another brand's logo mark, glyphs, product screens or wording. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/icon-deck/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's logo, names or screens.
- Every tile has the same edge depth, light direction and corner radius from start to end.
- No headline is longer than eight words, and only one is on screen at a time.
- Every switch between plum and blush is a push or a turn, not a cut.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
