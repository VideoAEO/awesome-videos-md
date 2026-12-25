# Small Print video style

A presenter talks to camera, then the picture cuts to an almost empty pale grey page with one small thing on it: a typed line, a row of pixelated objects, a little black-and-white picture, a phone, or a paragraph with one sentence marked in black. Then it cuts back to the face.

## At a glance

| | |
|---|---|
| **Good for** | Calm explainers about design, products and how people behave. YouTube videos from 4 to 12 minutes, with one speaker. |
| **Not good for** | Loud promos, fast list videos and anything that needs a lot of data on screen. |
| **Best audience** | People who like a quiet, thoughtful video with one idea on screen at a time. |
| **Pros** | Looks expensive and is simple to make. Every page is made in code, so there are no image credits to buy. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar) and a tight script, because there is little on screen to hide behind. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/small-print
```

Then open and look at every image in `styles/small-print/reference/` and pull a few frames from `styles/small-print/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/small-print/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what appears on the page. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the pages timed to it, and very quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam, in a room darker than the page |
| Pages, typing, objects and phones | HTML canvas filmed in Chrome, starting from `kit/sp.js` | Required, free |
| The black-and-white picture | Blender, run by Claude Code (`kit/sill.py`) | Your own photo or clip, turned grey |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts IBM Plex Mono, Source Serif 4 and Inter | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | Screenshots of the product, one or two photos, a logo |

**General vibe:** quiet and confident. Never show made-up figures or quotes as if they were real.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 45% full frame. If an AI presenter for that long costs too much, use more pages and say what the video loses.

**Does not make:** promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up app called "Dovemoor". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words and objects; keep the timing, sizes and empty space |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 33 seconds, so it is busier than a real video.

Copy the look, not the content: use my words and my objects, not our plants.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, make the words about a third bigger.
- **Page.** Flat pale grey with a paper texture so faint you barely see it. The texture never moves.
- **Presenter.** Full frame, footage exactly as filmed: no colour change, no dark corners. A slow push-in of about 1% a second is fine. A room darker than the page works best.
- **Empty space.** At least two thirds of every page stays empty.
- **Colours.** Page grey `#F2F2F2`: every page. Ink black `#050505`: words, highlight, button, arrow. Faded ink `#C4C4C4`: a line you have moved on from. Paper white `#FFFFFF`: app screens, arrow outline. Strong colour comes only from the thing being shown.

### On-screen type (set in code)

- **Typed lines:** IBM Plex Mono Medium, about 38 px. Lowercase, 7% letter spacing, black, thin cursor.
- **Button words:** IBM Plex Mono Medium, about 48 px. White on a square-cornered black box.
- **Thoughts and end card:** IBM Plex Mono Medium, about 45 px. Lined up on the left, letters fade in.
- **Quoted passage:** Source Serif 4, about 39 px. Normal sentences, black, 1.5 line height.
- **App screens:** Inter, 18 to 32 px. Only inside the phones.

## Shot types

1. **One typed line.** A few lowercase words and a cursor in the middle of an empty page.
2. **Pixelated objects.** A row of small objects as blocks of colour. One is in focus, the rest step back.
3. **Small grey picture.** A black-and-white picture about 40% of the width, with one thing in colour.
4. **Phones beside the face.** The presenter in a rounded card, a phone next to them, a big black arrow doing the tapping.
5. **Highlighted passage.** A short paragraph with one sentence marked in solid black.
6. **Typed button.** A black box that grows as its words are typed.

## Motion and pacing

- **A line types itself, then changes its mind.** Cut: A hard cut from the presenter to the empty page. Typing: About 17 letters a second in ours, 18 to 22 in the original, a little uneven, and the line stays centred as it grows. Cursor: A thin bar that stays solid while typing and blinks when it stops.
- **Objects arrive as blocks of colour.** Enter: Each one rises from below in about 1 s, slowing to a stop, 0.28 s apart. Focus: The one being talked about stays strong. The rest fade to about 25% and shrink a little, in 0.35 s.
- **A small picture pushes the words away.** Fade: The words drop to 40% just before they leave. Push: Words out to the left and picture in from the right, as one move, in about 0.65 s. Zoom: The picture creeps closer by about 1% a second.
- **The presenter shrinks to make room.** Shrink: Full frame to a rounded card in 0.65 s. Phones: The row rises from below in about 0.8 s. Arrow: A big black arrow glides in, taps, and the button changes. Next: The row slides on in 0.7 s and the next phone comes to full strength.
- **Black runs along one sentence.** Highlight: Solid black with white letters, slow at both ends: 3 s for a sentence that runs over two lines.
- **A typed button gets pressed.** Box: The black box grows with every letter, always centred. Arrow: It takes about 1.3 s to arrive, slowing as it lands. Press: The box dips by about 5% for a quarter of a second, then a hard cut back to the presenter.
- **Cuts:** hard cuts, about one every 6 seconds.
- **Presenter:** full frame for about 45% of the video.

## Sound

- **Voice:** leads everything. Type each word as it is said.
- **Music (optional):** very quiet, under the first 35 seconds only, then fade it out.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on the page (one typed line, one object, one picture, one screen or one marked sentence). Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types, or the presenter.
3. **Cost check.** The pages spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Pages.** Build each move from the closest page in `kit/`. Start each typed word as it is said.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: one thing in focus, no clipped words, no shaking text, nothing over the face.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put one thing on each page and leave the rest empty.
- Do keep typed lines short: under about ten words.
- Do type each word as you say it.
- Do make pictures black and white, and keep colour for the one thing that matters.
- Do go back to the face often: usually within 10 seconds, longer when you walk through a run of screens.
- Do keep the text small, but check you can read it on a phone.
- Don't fill the empty space. The emptiness is the style.
- Don't use capitals, bold headings or coloured words.
- Don't let words slide, zoom or shake while people are still reading them.
- Don't use fancy transitions between the face and a page. Cut. The one exception is the face shrinking into a card beside a phone.
- Don't add a second highlight to the same passage.
- Don't copy the example's words, plants or app name. Copy the look.

## Style values

```yaml
# No need to understand these. Claude reads them.
style: Small Print
format: 16:9, 30 fps
page: { colour: "#F2F2F2", texture: paper mottling, barely visible, never moves }
ink: { words: "#050505", faded: "#C4C4C4", highlight: "#050505 with white letters" }
colour: only in the object or picture being shown
presenter:
  room: darker than the page
  footage: as filmed, full frame, slow push-in ~1% a second
  card: { shape: rounded square, radius: 12%, shadow: soft, beside a screen }
type:                        # sizes at 1080p
  typed: IBM Plex Mono 500   # free, Google Fonts
    line: { size: 38px, case: lowercase, letter-spacing: 0.07em, align: centre }
    thought: { size: 45px, align: left }
    button: { size: 48px, colour: "#FFFFFF", box: "#050505", corners: square }
  quote: Source Serif 4 400  # free, Google Fonts
    { size: 39px, line-height: 1.5, width: 930px }
  screens: Inter             # free, Google Fonts
motion:
  typing: { speed: 17-22 letters/s, uneven, cursor: thin bar, blink: 0.9s }
  letter-fade: { each: 0.13s, speed: 17-19 letters/s }
  old-line-fades: { to: 25%, time: 1.6s }
  object-in: { from: below, time: 1s, slows to a stop, each one 0.28s after the last }
  step-back: { opacity: 25%, scale: 87%, time: 0.35s }
  sharpen: { blocks across: 11 > 16 > 26 > 46 > real, time: 0.45s }
  push: { time: 0.65s, direction: left, words and picture together }
  face-to-card: { time: 0.65s }
  highlight: { time: about 1.9s per full line, slow start and end }
  press: { scale: 95.5%, time: 0.28s }
  cuts: hard cuts, except face-to-card and push
pacing: { cut: ~6s, presenter on screen: ~45% }
sound:
  voice: leads
  music: optional, very quiet, opening only
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/small-print/) again and compare: every move in your video matches its clip there.
- Each page has one thing in focus and is mostly empty.
- Every typed word appears as it is said.
- Text holds still while people read it.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every fact came from me.
- The final file plays from start to end with sound.
