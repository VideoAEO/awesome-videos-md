# Olive Terrain video style

A vertical short that answers a "where" question. A speaker asks it up close, then a map with raised hills answers it. One country glows lime on an olive sea, its name is painted along the land, and the camera turns, flies and pulls back to a globe. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 45 seconds to 3 minutes where place matters: new markets, supply routes, where to set up a company. |
| **Not good for** | App demos, customer stories and topics with no places in them. |
| **Best audience** | Business viewers on YouTube Shorts, LinkedIn and Instagram. |
| **Pros** | Looks costly but is drawn in code from free height data. One long map shot can carry several points. |
| **Cons** | Real places need checked names and borders, and each second takes a while to render. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/olive-terrain
```

Then open and look at every image in `styles/olive-terrain/examples/keyframes/` and pull a few frames from `styles/olive-terrain/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/olive-terrain/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write where the camera is on the map and which pin, bar or line lands. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the map moves, pins and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Map, globe, camera, names and pins | Python with NumPy, OpenCV and Pillow, starting from `kit/tools/` | Required, free |
| Height of the land | Terrain Tiles, public elevation data on AWS | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone. Or leave the speaker out and open on the turning map |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Cut-out for the old chart | Blender (`kit/tools/lighthouse.py`) | An old public-domain photo, cut out |
| Assembly | ffmpeg, and the fonts Archivo, Barlow Semi Condensed and IM Fell English SC | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | A topic or script with one main place and one to three other places in it | Footage of a person talking (1080x1920 or larger, or an AI avatar), footage from the place, a logo |

**General vibe:** use real places, borders and distances for a real topic, and check each one. Only use an invented world if I ask for it.

**How much face:** recommend about 25% for this style, in visits of 3 to 9 seconds.

**Does not make:** product demo, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up service called "Nearhall" in an invented world. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the places, words and footage; keep the type, timing and light |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my places and words, not Torvay, Kestria, Solen or Nearhall.

## Look

- **Frame.** Made for 9:16 at 24 or 30 frames a second. For 16:9, keep the camera moves and leave more sea on both sides of the country.
- **Speaker.** Full frame, exactly as filmed: no colour change. Hard cuts between two crops.
- **Bottom fifth.** Leave it empty. Apps put their buttons there.
- **One lime country.** It is lime from start to end, and nothing else is.

- **Lime** `#A0B62A`: middle tone. The country the story is about, and only that one.
- **Olive sea** `#A5AD8D`: middle tone. Shallow water and most of the frame.
- **Deep olive** `#7F8972`: deep water, lower edge of the frame.
- **Grey land** `#6C7972`: countries that are not in the story.
- **Teal** `#1E506C`: second country.
- **Rust** `#BD8E67`: third country, brown on high ground.
- **Navy** `#282A62`: name bars, pins and the see-through wedge that shows how far you can reach.
- **Beacon red** `#CE2C3A`: the point on the map, first name bar.
- **Chart paper** `#CED6CE`: the old printed map.

### On-screen type (set in code)

- **Country name:** Archivo, extra bold, 118% wide, as long as about half the country. Capitals, letter gaps of 20 to 45% of the size, bent 15 to 45 degrees.
- **Name bar:** Archivo, same weight, about 45 px high on screen. White on navy or red, flat on the map beside its point.
- **Caption:** Barlow Semi Condensed Bold, 62 px. One or two short lines, centred at about 75% of the height.
- **Old chart:** IM Fell English SC, 30 to 130 px. Dark ink, bent round the harbour.

## Shot types

1. **The close face.** The head fills most of the frame. It asks the question or gives the answer, never the detail.
2. **The tilted country.** The lime country in the middle, a curved horizon and a strip of sky at the top.
3. **The old chart.** A printed map, soft at the edges, for anything that happened long ago.
4. **The cut-out on paper.** A black and white object and a round picture on a dotted lead, laid on the chart.
5. **Pins and name bars.** A red point of light with a bar and round pins gathered round it.
6. **The globe.** Every country in the story at once, with a dashed ring and small green lights.

## Motion and pacing

The camera moves for most of every map shot, and starts and stops softly. At rest, keep a slow drift.

- **Step closer on the question.** Start: The face already fills most of the frame. Cut: Jump about 30% closer on the second sentence, with no zoom you can see. A hand-held camera works too. Caption: Changes with each phrase. It stays in the same place through the whole video. Leave: A hard cut from the last word straight to the map.
- **Fly from one country to the next.** Start: Rest for a moment on the first country. Fly: 4 to 6 s in one move. About 4 s works well. Pull up a little in the middle. Route: A dashed line follows a round plane pin. Land: The lime country slides in and its point lights up red.
- **Drop pins, then sweep out.** Bar: A name bar grows out of the red point in about 0.4 s and its letters switch on in a mixed order. Pins: Round pins pop up from nothing in about 0.35 s, one for each thing you want to show. Swap: A navy bar slides over the red one when the name changes. Wedge: A see-through navy wedge opens from the point in about 2 s, and the camera follows it to the next country.
- **Turn the map to face you.** Start: Close, tilted and spun to the side. Start at about 96 degrees. Turn: About 4 s. Slow start, fastest just before the middle, long soft stop. Names: They are painted on the land, so they turn with it. Lines: A white glowing line races across the map in about 1.5 s, then its tail follows it out. The example uses two, for the start and end of a working day.
- **Cut to the old chart.** Rays: Thin lines shoot in from the edges in 0.6 s and meet at one point. Use about 30, warm white and a little uneven. Shrink: They hold for about half a second, then pull into the middle and leave a small glowing dot. Object: A hard cut to a black and white cut-out on the same chart. The example has a lighthouse. Round picture: It sits beside the object on a dotted lead that swings gently.
- **Tip up to the globe.** Start: The countries are squashed flat on the edge of the globe, under a dark blue sky. Turn: 3 to 5 s until every country in the story is in view. Tip up from below in about 3 s. Ring: A dashed ring grows from the point, with fine stripes inside it. Lights: Small green lights come on across the land as the ring passes them.
- **Pacing:** the map for about half the video or more, the speaker for about a quarter. A map shot can run up to 14 seconds as long as something new lands every 1 to 2 seconds.

## Sound

- **Voice:** leads everything. Start each move on the word that needs it.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, loudest peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the speaker says, and where the camera is. Check every place, border, date and distance, and list the source beside it. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The map spends no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real places.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Map.** Replace `kit/tools/world.py` with the real height tiles and real country shapes for my places (Natural Earth is free), then run `bake.py`.
8. **Build** each move from `kit/tools/film.py`, each caption on its spoken words.
9. **Render** the frames, join them with ffmpeg and add the voice.
10. **Check** a frame every half second: no cut-off name at rest, no caption over the mouth, nothing that floats or shakes.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give lime to one country and keep it lime all the way through.
- Do paint names flat on the ground, bent along the land.
- Do keep the camera drifting, and start and stop every move softly.
- Do put a pin or bar on the map for each thing that matters.
- Do go back to the face for the question and for the answer.
- Do check borders, names and distances when you use a real place.
- Don't use bright colours for countries that aren't in the story.
- Don't let names, pins or captions float above the map or shake.
- Don't show more than about four pins round one point.
- Don't cut from one map view to a similar one. Fly instead, or jump to a very different angle.
- Don't use the old chart for anything that happened recently.
- Don't grade or filter the speaker footage. Use it as filmed.
- Don't copy the example's words, places or name. Copy the look.

## Style values

```yaml
style: Olive Terrain
format: 9:16, 1080 x 1920, 24 or 30 fps
colour:
  subject: "#98AD28 low ground, #ABC036 high"   # one country only
  sea: { shallow: "#AAB291", mid: "#8F977E", deep: "#7F8972" }
  other-land: { grey: "#6C7972", dark: "#4B5948", khaki: "#6F6A49" }
  teal: "#1E506C"
  rust: { low: "#C89A74", high: "#6E5539" }
  navy: "#282A62"
  beacon: "#CE2C3A"
  caption-box: "rgba(52,56,46,.47)"
relief:
  height data: public elevation tiles
  light: from the upper left, three sizes of shading added together
  coast: raised edge, thin dark shadow on the sea, pale rim in the water
type:
  names: { font: Archivo 760, width: 118%, gaps: 20-45%, bend: 15-45 degrees, flat on the map }
  name-bar: { font: Archivo 760, white on navy or red }
  caption: { font: Barlow Semi Condensed Bold, size: 62px, two lines at most, middle of block at 75% }
  chart: { font: IM Fell English SC }
camera: { field of view: 34 degrees, lean: 25-45 degrees on close shots, 0 on the globe }
moves:
  turn: { 4s, spin about 90 degrees, soft start and stop }
  line: { 1.5s across the frame, glow, tail follows out }
  rays: { 30-40 lines, 0.6s in, 0.5s hold, 0.7s shrink to a dot }
  fly: { 4-6s, one take }
  bar: { 0.4s, grows out of the point, letters switch on in mixed order }
  pin: { 0.36s, pops to 105% then settles }
  wedge: { 2s, camera follows }
  globe: { 3-5s, from edge-on to all countries in view }
pacing: { map shots: 5-14s, speaker: 3-9s, one small event every 1-2s on the map }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, loudest peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/olive-terrain/) again and compare: every move in your video matches its clip there.
- Only one country is lime.
- Every name lies flat on the land and turns with it.
- Every border, name, date and distance is checked.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
