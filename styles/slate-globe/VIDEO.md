# Slate Globe video style

A dark globe, a big running year and a count that climbs. The camera flies from place to place, a marker lands, and a card tells its story in one line. Music led; a voice is optional.

## At a glance

| | |
|---|---|
| **Good for** | Stories that are a list with places and dates: customers by year, offices, launches, a company's history. From 40 seconds to 12 minutes. |
| **Not good for** | App demos, and topics with no places or dates in them. |
| **Best audience** | Curious viewers on YouTube, and buyers or investors who want to see growth. |
| **Pros** | Made from a plain list, so new data makes a new video. No image model, no credits, fast to render. |
| **Cons** | Needs a real list with checked places and dates. Dark and calm, so it is not for loud promos. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/slate-globe
```

Then open and look at every image in `styles/slate-globe/examples/keyframes/` and pull a few frames from `styles/slate-globe/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/slate-globe/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note what the scene shows, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## What is different for this style

These points win over the stages above.

- **Types and sizes.** Offer only an explainer or a thought leadership video, at 16:9 or 9:16. For a promo or a demo, suggest another style from `styles/index.md`.
- **Voice.** Ask me whether I want one. If not, the script is the on-screen words: the title, one sentence for each card, and the closing line.
- **Sound.** Music only. Add no sound effects.
- **Credits.** None are needed, unless I choose an ElevenLabs voice. Say so instead of giving a cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Globe, camera, markers, cards and numbers | Google Chrome with Playwright and D3, starting from `kit/` | Required, free |
| Map shapes | Natural Earth, downloaded by `kit/mkworld.py` | Required, free |
| Card pictures | My own photos, or small scenes made in Blender (`kit/pics.py`) | Leave the picture out |
| Voice (optional) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or no voice |
| Font | JetBrains Mono, included in `kit/fonts/` | Included |
| Music | A calm public-domain track (CC0, free for any use). Ours is in `sounds/README.md` | Leave it out |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | One list: a place, a date and a type for each entry (20 or more works best) | For three to six entries: a name, one sentence, two small facts and a picture (900 px wide or more). A logo |
| Thought leadership | The same list, and the one thing it shows | A logo |

**General vibe (no list):** if I have no list, find public data with a source, show me the list and the source, and wait for my yes. Never show made-up numbers as if they were real.

**Does not make:** product demo, testimonial, social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up invoicing tool called "Pellmere" and its made-up customers.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (41 s, 16:9, music only) | Watch it first, start to end |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the list, the words, the types and the colours. Keep the map, the timing and the layout |

Copy the look, not the content: use my places and words, not Pellmere, Saltrise Bakery, Studio Marimba or Hoshi Night School.

## Look

- **Frame.** Made for 16:9 at 30 frames a second. For 9:16, put the year and count at the top, the globe in the middle and the card in the lower half, and leave out the timeline.
- **Four corners.** Year top left, count top right, card on the left below the year, ranked list bottom right. The timeline runs along the bottom edge, in one quiet blue.
- **The stop.** Hold the place right of the centre (about 62% across, 52% down), so the card on the left never covers it.
- **Map.** Flat land, flat sea, faint borders and rivers. No hills, no labels, no satellite pictures. When the whole globe is in view it darkens a little towards the rim and has a faint blue glow. Markers fade before they reach the numbers, the list or the timeline.

- **Deep sea** `#0E2336`: seas and lakes.
- **Slate land** `#3B404C`: all land, one tone.
- **Border** `#544E4C`: country lines, barely there.
- **Space** `#010308`: behind the globe, with a faint blue glow at the rim.
- **Ice white** `#F3FAFA`: the year, the count and names.
- **Signal blue** `#74A7F2`: small headings and second numbers.
- **Types:** `#F6BE2C`, `#4C97FF`, `#EF4448`, `#A98CF5`, `#2FD0DE`, `#FF9A3D`. One colour for each type, up to six types.

### On-screen type (set in code)

- **Year:** JetBrains Mono ExtraBold, 100 px. Top left, soft blue glow. Whole years only.
- **Count:** JetBrains Mono ExtraBold, 88 px. Top right, lined up on its right edge.
- **Second number:** JetBrains Mono Bold, 34 px. Signal blue, under the count.
- **Small headings and card labels:** JetBrains Mono Regular, 16 to 28 px. Capitals, letter gaps of about a quarter of the size.
- **Marker name:** JetBrains Mono Bold, 23 px. White, centred under the marker.
- **Card title:** JetBrains Mono Bold, 36 px. White, one line.
- **Card text:** JetBrains Mono Regular, 20 px. Two lines at most.

## Shot types

1. **The horizon.** A slow, wide curve of the globe with the title in the empty space above it.
2. **The stop.** Close on one place. Marker, name, card and a thin line that joins them.
3. **The flight.** The whole globe for a moment, while the camera crosses an ocean and the year runs.
4. **The ranking.** The small list comes forward and fills the frame over a darkened globe.
5. **The filling globe.** The globe turns and markers land every fraction of a second.
6. **The final rows.** Every marker leaves the globe and lines up with its own kind.

## Motion and pacing

From the first stop to the last, the numbers stay on screen while the camera flies. Nothing cuts: every change of place is a flight.

- **Dive in from the horizon.** Title: Three lines appear in about 0.5 s over the globe. They sit in the empty space above a wide horizon and stay for about two seconds. Turn: The globe turns slowly, about 7 degrees a second. Dive: About 2 s down to the first place, soft start and stop. Numbers: The title fades out first, then the year, count, list and timeline fade in over about a second, before the camera lands.
- **Land on one place.** Ring: A thin circle appears first, grows and fades out in under a second. It reaches about 120 px wide at a stop and 70 px on the full globe. Marker: The icon fades up inside the ring in about 0.2 s, its name just after. It also grows into place. Count: The count, the list and the timeline all change on the same frame as the ring. Card: Fades in over about 0.35 s, stays for about 2.4 s, then fades out before the camera leaves. Lead line: A thin line joins the marker to the card in the marker's colour.
- **Fly to the next place.** Rise: The camera pulls up until both places fit in view. For a far place that means the whole globe; a near one needs only a small rise. Cross: It turns the globe in one curve towards the next place. Drop: It comes down at the same speed. The whole flight takes about 2.3 s. Year: Runs while the camera flies, fastest in the middle, and holds still at every stop.
- **Bring the ranking forward.** Come forward: The small list grows from the corner to the centre in about 1.1 s and the globe darkens behind it. Bars: The leader always fills the full width. The others are measured against it. Swap: When a type passes another, the two rows trade places, and the lower one fades while they cross. It takes about 0.2 s. Go back: It shrinks into its corner in about a second.
- **Fill the globe.** Turn: The globe turns steadily, about 29 degrees a second. Land: A new marker every 0.07 to 0.2 s, each with its own small ring. Edge: Markers fade as they reach the rim or the numbers, so nothing pops off or sits under text. Timeline: One column per year grows along the bottom, all in one quiet blue so it isn't mistaken for a type.
- **Line everything up.** Clear: The numbers fade in about 0.7 s and the globe is alone. Lift off: Every marker flies to its place, one after another, in about 2 s in all. Rows: One row per type, longest first. Total: The number at the end of each row counts up as its markers arrive.
- **Pacing:** one place about every five seconds: a card for about 2.4 seconds, then a flight of about 2.3 seconds. With a voice, stretch the stop until the sentence ends.

## Sound

- **Music:** calm and instrumental, the whole way, soft at the start and the end.
- **Sound effects:** none.
- **Voice (optional):** speak during stops, stay quiet during flights. Keep the music at least 18 dB quieter than the voice.
- **Mix:** about -18 LUFS (the loudness unit video sites use) with music only, -14 LUFS with a voice, loudest peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **List.** Make one table: place, longitude and latitude, date, type. Check every row and note its source. The count, the bars and the timeline all come from this table.
2. **Stops.** Pick three to six entries that get a card. Write a name, a sentence of at most 70 letters and two small facts for each.
3. **Script.** Title, stops, what the ranking shows, and the closing line. Show it to me with the table and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

4. **Shots.** Give every part one of the six shot types.
5. **Stills.** One finished still per shot, made with the kit and my real list.
6. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Data.** Put my list in `kit/places.js`, one row for each entry, and the type names, colours and icons in `kit/sg.js`. Then change `kit/film.js` to match: `kit/README.md` lists every part.
8. **Render** the frames with `kit/capture.py`, then join them and add the music with `kit/as.sh`.
9. **Check** a frame every half second: the count equals the number of markers so far, the bars add up to the count, no card covers its marker, no text is cut off.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio.

## Do's and don'ts

- Do give each type one colour, use it on the marker, the bar and the card, and use it for nothing else.
- Do keep the year and the count on screen from the first stop to the last.
- Do run the year while the camera moves and hold it still at stops.
- Do change the count on the same frame the marker lands.
- Do drive every number from one list of dates, so nothing can disagree.
- Do check every place, date and figure, and name your source on screen or in the description.
- Don't put bright colours on the map itself.
- Don't stop at every point once you have more than about ten a minute. Fill the globe instead.
- Don't use a font whose digits change width.
- Don't cut between two places. Fly.
- Don't write more than two lines on a card.
- Don't cover the marker with the card, the list or the count.
- Don't copy the example's words, places or names. Copy the look.

## Style values

```yaml
style: Slate Globe
format: 16:9, 1920 x 1080, 30 fps
colour:
  sea: "#0E2336"
  land: "#3B404C"        # one tone, no hills
  border: "#544E4C"      # 1-3px with a darker core
  space: "#010308"
  text: "#F3FAFA"
  heading: "#74A7F2"
  timeline: "#6F93CC"
  quiet-text: "#8A919D"
  types: ["#F6BE2C", "#4C97FF", "#EF4448", "#A98CF5", "#2FD0DE", "#FF9A3D"]
type:
  font: JetBrains Mono
  year: { 800, 100px, top left }
  count: { 800, 88px, top right }
  heading: { 400-700, 16-28px, capitals, letter gap 0.25em }
  marker-name: { 700, 23px, under the marker }
card: { 520 x 640px, "rgba(9,14,28,.96)", corners 18px, picture 460 x 258px, two lines of text, two small facts }
camera:
  stop: globe radius about 3,000px, tiny drift
  whole globe: radius 455px
  flight: { 2.3s, up over the globe and down again, soft both ends }
moves:
  title: { 0.5s in, 0.6s out }
  dive: 2.1s
  ring: { 0.9s, grows to 120px and fades }
  marker: { 0.2-0.3s }
  card: { in 0.35s, hold 2.4s, out 0.35s }
  ranking: { forward 1.1s, back 0.9s, rows swap 0.2s }
  fill: { turn 29 degrees a second, a marker every 0.07-0.2s }
  rows: { 1.1s for each marker, 0.009s apart }
pacing: one place about every 5s, cards never during a flight
sound:
  music: calm, instrumental, the whole way
  sfx: none
  master: { music only: -18 LUFS, with voice: -14 LUFS, loudest peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/slate-globe/) again and compare: every move in your video matches its clip there.
- The count, the bars and the timeline agree on every frame.
- Every place, date and figure is checked, and the source is named.
- The camera starts and stops softly, and never cuts.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end.
