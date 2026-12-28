# Cobalt Hexagon video style

A calm news-explainer style. A presenter tells the story, and the graphics sit on warm beige paper: names in hexagons joined by thin lines, one of them always cobalt. A chart, a list or a quote appears only when the story needs it.

## At a glance

| | |
|---|---|
| **Good for** | Stories about who depends on whom: suppliers, owners, partners, markets, rules. Explainers from 2 to 5 minutes. |
| **Not good for** | Product demos with app screens, fast promos and brand films. |
| **Best audience** | Business viewers who want a clear take on a complicated story. |
| **Pros** | Makes a web of names easy to follow. Everything but the face is made with free tools. |
| **Cons** | Leans on a speaker on camera (your own footage or an AI avatar) and on real figures with sources. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/cobalt-hexagon
```

Then open and look at every image in `styles/cobalt-hexagon/reference/` and pull a few frames from `styles/cobalt-hexagon/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/cobalt-hexagon/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (the presenter, a paper page or a quote). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the words and graphics timed to it, and quiet music only if I want it and a few soft whooshes, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. With no face at all, let the paper pages carry the story |
| Paper, hexagons, lines, charts and quotes | HTML canvas filmed in Chrome, starting from `kit/scenes.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Inter Tight, Nunito Sans, Outfit and Newsreader | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, short clips of the topic |
| Thought leadership | The point in one sentence, the names involved and how they connect, one figure with its source, and presenter footage as above | A logo |

**General vibe:** use made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 60 to 65%, not 20%. If an AI presenter for that long costs too much, use more paper pages and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up supplier tool called "Kelderby". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the names, words and figures; keep the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 33 seconds, so it is much busier than a real video.

Copy the look, not the content: use my names, words and figures, not our boxes, mills and shops.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the main hexagon at the top and run the lines down.
- **Presenter.** Full frame, or inside a hexagon next to a quote. A small paper tag gives the name once.
- **Footage.** Exactly as filmed: no colour change, no filter, no dark corners.
- **Paper.** Warm beige with a soft pressed grain and very low contrast. Four sheets swap 6 times a second, so it feels alive while the words hold still.
- **Hexagons.** Point at the top, sharp corners, flat colour, with a soft dark edge at the top left as if pressed into the paper. The main one is cobalt.
- **Lines.** Thin, dark, with round bends. They leave side by side and fan out. Dots travel along them.
- **Quotes.** White serif words in a dark hexagon, over a blurred, darkened picture.
- **Colours.** Paper `#E2DED4`: every graphic page and the name tag. Cobalt `#2151E6`: the main character. On the end card, your brand. Ink `#04183A`: other key names, travelling dots. Teal `#00648F`: people and firms around it. Deep teal `#1D5A66`: small unnamed hexagons. Navy `#1B3F8F`: a few of the smaller names. Label black `#050505`: chart labels and headings. Chart green `#12A08C`: the filled shape on a chart. Line green `#0B4A3C`: the thin line on a chart. Break red `#A81E2C`: the link that fails. Stopped slate `#565D73`: a hexagon that has gone quiet. Quote blue `#6CCBF5`: key words in a dark quote. Cobalt goes to one name only.

### On-screen type (set in code)

- **Name in the main hexagon:** Inter Tight SemiBold, about 64 px. White capitals, slightly spaced.
- **Heading on paper:** Inter Tight Bold, 78 to 96 px. Black on paper or white on ink, letters close together.
- **Name tag:** Inter Tight ExtraBold and Regular, 41 px and 33 px. Black on a paper strip.
- **List row:** Nunito Sans SemiBold, about 58 px. Name left, figure right, dots between.
- **Big figure:** Outfit Light, about 88 px. White, in a black label.
- **Months and guides on the chart:** Outfit Light, 30 to 32 px. Black, under the line.
- **Quote:** Newsreader Medium, about 90 px. White on dark, key words in pale blue.
- **End card:** Inter Tight Bold, about 190 px, tagline 62 px. Black on paper.

## Shot types

1. **Presenter with a name tag.** Full frame. A small paper strip gives the name of the show or the person.
2. **Chart with a black label.** A flat line, a green shape that climbs over it, and one big figure. The source goes in the corner.
3. **Who depends on whom.** One big hexagon on one side, thin lines running out to many small ones.
4. **List off a giant hexagon.** A hexagon too big for the frame holds the title. The rows sit beside it.
5. **Quote and face.** A dark hexagon holds the quote and a smaller one holds the speaker.
6. **Chain with a break.** A few large hexagons in a row. Colour shows which ones still work.

## Motion and pacing

- **A paper tag slides open beside the speaker.** Line: A thin upright line of paper appears next to the speaker. Open: It widens into a strip in about 0.65 s, slow at both ends. Words: The name and the line below slide out from behind the hexagon. Close: The strip folds back to a line in 0.35 s, then a hard cut to a tighter shot.
- **One line stays flat, the other climbs.** Start: A black line, the months and the dashed guides draw in within about a second. Flat: A thin green line with a dotted fill draws across in 1 s, and a small black label names it. Climb: A solid green shape fills from left to right in about 2.2 s, going up in steps. Ride: A black label travels along its top edge, and the figure in it changes with the height. Hold: Everything stops, so the gap between the two is easy to read.
- **Lines run from one name to many.** Pop: The main hexagon grows a little too big, then settles, in 0.4 s. Press: A soft dark edge fades in at the top left, as if it were pressed into the paper. Run: Fifteen thin lines leave side by side, then fan out with round bends. Land: A small hexagon pops up where each line stops. Travel: Dots keep moving along the lines while everything else holds still.
- **The hexagon grows into a list.** Pull in: The lines and small hexagons draw back into the main one in about half a second. Grow: It turns from cobalt to ink and fills the left edge in 0.7 s. Rows: Each row drops from the one above, about 0.24 s apart. Slide: The name and the figure slide out from behind the edges, then the dots join them. Mark: The row that matters gets a red ring while the others fade back.
- **Two hexagons, one quote.** Face: The speaker pops up inside a hexagon, then moves aside. Open: A small dark hexagon grows to fill most of the frame in 0.7 s. Wipe: A blurred, dark picture wipes across inside it. Words: The lines slide in from the right, 0.1 s apart. Mark: The key words turn pale blue from left to right. Drift: Two short white rules slide slowly in opposite directions.
- **A link snaps and the colour drains.** Warn: The dots and the ring round the first hexagon turn red. Snap: The line breaks in the middle with a few red sparks, and the loose ends curl away and fade. Drain: Each hexagon in the chain turns slate, one after the other, in 0.6 to 0.75 s each. Reroute: A new line draws in from a second supplier in 0.6 s. Return: The colour comes back in the same order.
- **Cuts:** hard cuts. Inside a paper page, one graphic can grow into the next.
- **Presenter:** on screen for about 60 to 65% of the video. A paper page or a quote lasts 5 to 10 seconds, then come back.

## Sound

- **Voice:** leads everything. Bring in each hexagon, row or figure as it is said.
- **Music (optional):** quiet, about 20 dB under the voice.
- **Sound effects:** a few soft whooshes when a page opens or a hexagon grows. Nothing on the small hexagons, the dots or the counting figure.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Mark who the main character is (the cobalt one), who depends on whom, each figure with its source, and the one quote. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest scene in `kit/scenes.js`. Start each graphic on the word it shows.
8. **Render** each scene with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped words, no words that move after they land.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give the cobalt to one name only, and keep it for the whole video.
- Do let the lines mean something: each one should be a real link between two things.
- Do put one idea on each page: one chart, one list or one quote.
- Do say where every figure comes from in the bottom right corner.
- Do turn a hexagon slate when it stops, and bring its colour back when it starts again.
- Do go back to the speaker as soon as the point is made.
- Don't fill the page with named hexagons. Five or six names are enough; leave the rest blank.
- Don't move or shake the words once they have landed.
- Don't use red for anything except the thing that breaks.
- Don't add a second bright colour next to the cobalt.
- Don't add a filter or a vignette to the speaker.
- Don't copy the example's words, names or figures. Copy the look.

## Style values

```yaml
style: Cobalt Hexagon
format: 16:9   # all sizes below are at 1920x1080, 30 fps
paper: { fill: "#E2DED4", soft pressed grain, 4 sheets swapped 6 times a second, very low contrast }
colours: { main: "#2151E6", ink: "#04183A", teal: "#00648F", deep: "#1D5A66", label: "#050505", navy: "#1B3F8F", chart: "#0B7F72 at the top to #19B79C at the base", chart-line: "#0B4A3C", break: "#A81E2C", stopped: "#565D73", quote: "#6CCBF5" }
hexagon:
  shape: point at the top, sharp corners
  main: { radius: 236px }
  chain: { radius: 112 to 190px }
  named: { radius: 52 to 72px }
  blank: { radius: 18 to 34px }
  inner edge: soft dark shadow at the top left, about 7% of the radius
  outline: { gap: 20 to 30px, 5 to 7px wide, "#5A5F66", rounded corners }
lines: { 3.4px, "#12324A", 13px apart where they leave, round bends of 60px }
dots: { radius: 6.5px on thin lines, 14px on thick ones, thin: 0.4 of the line each second, thick: about one full line each second }
name-tag: { 504x168, right of the speaker, paper fill, hexagon marker 34px }
label: { "#050505", corners 24px, curved pointer, figure 88px }
quote: { hexagon radius 640px, picture blurred and darkened, text 90px on a 112px step }
type:
  names and headings: Inter Tight 600 to 800, letter spacing -2.5% on headings, +4.5% on hexagon names   # free, Google Fonts
  rows: Nunito Sans 600 and 800   # free, Google Fonts
  figures: Outfit 300   # free, Google Fonts
  quotes: Newsreader 500   # free, Google Fonts
motion:
  pop: { 0.42s, to 114% then back to 100% }
  tag-open: { 0.65s, close: 0.35s }
  line-run: { about 1s each, spread over 1.85s }
  grow-to-edge: { 0.7s, ease in and out }
  row-in: { 0.36s, 0.24s apart }
  quote-open: { 0.7s }
  key-words: { 0.5s, left to right }
  snap: { sparks 0.38s, curl back 0.9s }
  drain: { 0.6 to 0.75s per hexagon }
  chart-climb: { 2.2s, ease in and out }
sound:
  voice: leads
  music: quiet, about 20 dB under the voice
  sfx: a few soft whooshes on big page moves
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/cobalt-hexagon/) again and compare: every move in your video matches its clip there.
- Nothing covers the face.
- Only one name is cobalt, from start to end.
- Every line stands for a real link, and every figure has its source on screen.
- Red appears only on the thing that breaks.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
