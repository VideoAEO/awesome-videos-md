# Lime Border video style

A vertical short about one real place and the odd thing going on inside it. The picture changes about every second (the street, close-ups, a presenter, a newspaper page, a flat lime map on dark grey), while one lime caption stays in the same spot from start to end.

## At a glance

| | |
|---|---|
| **Good for** | Shorts that explain how something hidden works: a supply chain, a rule, a price, a company. About 30 to 100 seconds, for Shorts, Reels, TikTok and LinkedIn. |
| **Not good for** | App demos, long tutorials and launch films. |
| **Best audience** | Curious business viewers who stop for "wait, how does that work?". |
| **Pros** | Easy to follow with the sound off. Works with phone footage. The graphics are simple and quick to change. |
| **Cons** | It needs a real place to look at, and a lot of short shots. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lime-border
```

Then open and look at every image in `styles/lime-border/examples/keyframes/` and pull a few frames from `styles/lime-border/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lime-border/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content, one short phrase per line (each line becomes one lime caption), and beside each line write what is on screen (presenter, the place, a close-up, the map, a page, or the view from above), with the source of every claim. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, every cut and caption timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The place, the close-ups and the view from above | My own phone footage of the real place | **Blender** with Python (`kit/blender/`), free, as in our example. Free stock such as Pexels for close-ups |
| Captions, labels, map and pages | HTML canvas filmed in Chrome, starting from `kit/film.js` | Required, free |
| The presenter (optional) | My own camera footage, or **HeyGen** (a digital twin or a stock presenter) | Film myself on a phone, or leave the face out |
| Voice | The voice in the presenter footage. For an AI voice, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script myself |
| Assembly | ffmpeg, and the fonts Inter, Playfair Display and Source Serif 4 | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | The story in one sentence, and a source for each claim. The name of the place it happens in | 5 to 10 short vertical clips of the place (1080x1920 or larger), presenter footage, a page or document to show, a logo |

**General vibe:** this style tells a true story about a real place. Never show made-up figures or a made-up newspaper page as if they were real. If I have no source, help me find a public one first.

**Does not make:** product demo, promo, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up buying club for cafés called "Pennywharf". The street, the newspaper and every number in it are invented. The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (32 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every scene | Start from this code. Keep the caption, the label, the map and the timing; put my place and my words in |

Where a key frame and `examples/preview.mp4` differ, go by the video. The example cuts about every 2 seconds so each move is easy to see; aim for about one new picture a second in a finished short.

Copy the look, not the content: use my story, my place and my numbers, not our cafés.

## Look

- **Frame.** Made for 9:16 at 25 or 30 frames a second. For 16:9 or 4:5, keep the caption centred at about 76% of the height.
- **The place.** One ordinary building or room, in natural colour and real light. Come back to it several times.
- **The caption.** Always there, always in the same spot. It is the one thing that never changes.
- **The map.** Flat lime land on dark grey. No borders, no names, no texture.
- **Presenter.** Full frame. Footage exactly as filmed: no colour change, no cut-out.
- **Colours.** Lime `#CFD800`: the caption, the map and the markers. Caption ink `#0B0B0B`: words on lime, icons, dashed lines. Map grey `#353535`: the flat page behind the map. Label black `#050505`: the stepped label and price tags. White `#FFFFFF`: label words, arrow, page cards. Highlighter `#E9F06A`: one key line on a page or card. Brick `#9A4A33`: our street, not a rule.

### On-screen type (set in code)

- **Caption:** Inter SemiBold, 38 px on a 1080 px wide frame. Near-black on an 80 px tall lime pill with round ends.
- **Stepped label:** Inter ExtraBold, 74 px, 128 px on the end card. White on black, the box follows the length of each line.
- **Price tag:** Inter ExtraBold, 54 px. White on a small black box beside the map.
- **Card title:** Inter ExtraBold, 62 px. Near-black on a white card.
- **Newspaper headline:** Playfair Display Black, 83 px. Only on the page itself.
- **Newspaper text:** Source Serif 4, 37 px. Real sentences, so a paused frame still reads.

## Shot types

1. **The street.** One ordinary building in sun and tree shade, seen from across the road.
2. **The presenter.** Straight to camera, with the caption over the chest, never the face.
3. **The stack.** The things you just saw, side by side in one frame.
4. **The map.** Flat lime land on dark grey. No borders, no place names.
5. **The page.** A news story full frame, with dark corners and one marked line.
6. **From the air.** The same place from high up, so its size becomes the joke.

## Motion and pacing

- **The caption that never moves.** Pill: 80 px tall, centred, about three quarters of the way down the frame. Change: The words swap in one frame. No fade, no bounce, no slide. Length: One to seven words, on screen for about half a second to two seconds. Punch-in: A hard cut to a slightly closer crop, often in the middle of a sentence.
- **Name it, show it, next.** Cuts: One close-up per thing, 0.4 to 0.9 s each. Match: The picture lands on the word that names it. Stack: The same shots then share one frame, all still moving. The original uses four squares; ours uses three bands. Hold: About 1.5 s in ours, so the list becomes one idea. The original holds it for about 2.4 s.
- **Point at the odd thing.** Camera: A slow sideways drift, as if held by hand. It never shakes. Label: A black label pops up about a second in, in under 0.3 s. Arrow: A white curved arrow draws from the label to the door in about 0.4 s. Closer: A hard cut to a nearer view while the sentence goes on. This cut is our addition.
- **A lime map with one job.** Land: Flat, one colour, no names and no borders. Lines: Thin dashed lines run from each place to one point. Return: White £ coins travel back along the same lines. In the original a single money sign pops up on the map. Price: In ours, the tag changes from £9.40 to £6.10 in one step.
- **Show the proof, then the rule.** Page: Fills the frame with dark corners and creeps forward slowly. Marker: In ours, a yellow-green marker runs over the headline in about 0.4 s a line. Card: The next proof is a white card, stuck over a view of the same building. Blur: The view behind goes soft, so the card is all you read.
- **From one door to the whole town.** Rise: One unbroken move from the door to the rooftops, in about 3.4 s. The original does the opposite, from space down to a pin. Pin: A marker drops on the roof as the rooftops come into view. Dots: Lime dots switch on across the town, a few every frame. Land: The camera slows to a stop and holds for about a second.
- **Cuts:** hard cuts only. No fades, slides or flashes.
- **Rhythm:** about one new picture a second. Close-ups last 0.4 to 0.9 seconds, the presenter one to three.
- **Presenter:** about 20% to a third of the video, in short visits.

## Sound

- **Voice:** leads everything. Each cut and each caption lands on the first word of its phrase.
- **Place sound:** a little natural street or room sound under the shots of the place, if you have it.
- **Music (optional):** 18 dB or more under the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Start with the ordinary-looking place, then the odd fact about it. One phrase of one to seven words per line. Beside each line, the picture. Beside each claim, its source. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every line one of the six shot types or a close-up. Say which shots come from my footage and which you will build.
3. **Cost check.** The graphics and Blender scenes spend no credits. Tell me the cost of the avatar and voice, if I use them, and roughly how long the Blender scenes take to render.
4. **Stills.** One finished still per shot type, made with the kit from my real content.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Get the presenter footage or the voice-over, and the time of every spoken word.
7. **The place.** Cut my footage, or build the scenes from `kit/blender/`. Render test stills small first.
8. **Graphics.** Build the captions, label, map and pages from `kit/film.js`. Start each caption on its first word.
9. **Render** each scene with `cap.py`, then join them with ffmpeg and add the voice.
10. **Check** a frame every half second: the caption is on every shot and never moves, nothing covers the face, every word is spelled right.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the caption in exactly the same place in every shot, over the presenter, the street, the map and the page.
- Do cut to the thing on the word that names it.
- Do build the story around one place people could walk past.
- Do show the page or the document behind each big claim.
- Do let the map do one thing. One point, one direction, one result.
- Do hold the odd fact a little longer than the shots before it.
- Don't animate the caption. No karaoke words, no bounce, no colour change.
- Don't put lime on labels, arrows or cards. It belongs to the caption and the map.
- Don't add place names or borders to the map.
- Don't use fades, slides or whooshes between shots.
- Don't cover the presenter's face with a caption or a label.
- Don't show made-up figures as real ones. Our numbers are invented for this page.
- Don't copy the example's story, numbers or name. Copy the look.

## Style values

```yaml
style: Lime Border
format: 9:16, 1080x1920
caption:
  pill: { fill: "#CFD800", height: 80px, side padding: 22px, corners: fully round }
  text: { font: Inter 600, size: 38px, colour: "#0B0B0B" }
  place: { centre: x 50%, y 76% }
  change: { hard swap in 1 frame, 1 to 7 words, 0.5 to 2s each }
label:
  box: { fill: "#050505", one step per line, corners: 18px }
  text: { font: Inter 800, size: 74px, colour: white }
  in: { pop from 0 in 0.28s with a tiny overshoot }
  arrow: { white, 11px, curved, draws in 0.44s }
map:
  page: "#353535"
  land: { fill: "#CFD800", no borders, no names }
  lines: { "#0B0B0B", 4.5px, dashes 13 on 10 off }
  tag: { white on "#050505", Inter 800, 54px }
page:
  corners: { dark vignette, about 85% black at the very edge }
  marker: { "#E9F06A", multiply, 0.4s a line }
  card: { white, square corners, 82% of the width, over a blurred view (16px) }
presenter: { full frame, two sizes 15% apart, footage as filmed }
motion:
  cuts: hard cuts only
  camera: { slow hand-held drift, under 15px, no shake }
  rise: { 3.4s, slow at both ends }
pacing: { average shot: 1.1s, close-ups: 0.4 to 0.9s, map: 1.5 to 5s }
sound:
  voice: leads
  music: optional, 18 dB or more under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lime-border/) again and compare: every move in your video matches its clip there.
- The caption is on every shot, in the same place, and changes in one frame.
- Lime appears only on the caption, the map, its markers, and a few real objects at most.
- The map has no names and no borders.
- Every claim and number came from me or a source I agreed to.
- No caption or label covers the face.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
