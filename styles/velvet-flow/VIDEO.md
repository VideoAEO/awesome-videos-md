# Velvet Flow video style

One person talks to the camera while a small white flow chart builds in front of them: heading, icon, then steps joined by one travelling arrow. Tall thin captions run under the chin. An icon can sit on the raised palm, or two can sit each side of the head for a comparison. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 20 to 70 seconds that explain a process, a cost breakdown or a before and after. |
| **Not good for** | App demos and topics with no steps to follow. |
| **Best audience** | Buyers and teams who scroll on a phone, often with the sound off. |
| **Pros** | One shot and one chart carry the whole video. Everything on top is made in code, so there are no image credits to buy. |
| **Cons** | Needs footage of a person talking, with room below the face for the chart. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/velvet-flow
```

Then open and look at every image in `styles/velvet-flow/examples/keyframes/` and pull a few frames from `styles/velvet-flow/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/velvet-flow/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write which step of the chart appears, and on which word. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the chart, icons and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Chart, icons and captions | HTML canvas filmed in Chrome, starting from `kit/vf.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone, a step further back than usual |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Instrument Serif, Newsreader and Gupter | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | One process, cost or comparison in two to four steps, with real numbers if you have them, and footage of a person talking (1080x1920 or larger, or an AI avatar) | A second result to compare, a logo for the end card |

**General vibe:** calm and quick, like a smart friend drawing on a napkin. Use my real numbers. If a number is an example, say so in the caption.

**How much face:** all of it. The speaker is on screen from start to end card, and the chart sits in front.

**Does not make:** product demo, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up size helper called "Sleevewick". The numbers are invented. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (23 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the numbers, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my numbers, words and icons, not Sleevewick or its jackets.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the speaker on the left and the chart on the velvet at the right.
- **Speaker.** Exactly as filmed: no colour change, no dark corners. Hard cuts only.
- **Velvet.** A dark base in front of the lower part of the shot, never over the face. If the speaker wears dark clothes and the shot reaches the bottom of the frame, leave it out.
- **Bottom of the frame.** Leave the last 250 px empty. Apps put their buttons there.
- **White only.** Every mark on top is white. No second colour.

- **White** `#FFFFFF`: every word, icon and arrow.
- **Velvet** `#130C1D`: the dark base under the chart.
- **Fold** `#2C1F40`: soft light on the velvet, near the edges.
- **Soft glow** `#D6C4FF`: A thin glow round white marks.
- **Ink** `#241B30`: words on the white title plates.

### On-screen type (set in code)

- **Caption:** Instrument Serif, 100 px. One to five words of what is being said, just under the chin.
- **Last words:** Instrument Serif, 160 px. The one line worth remembering, about 1.6 times bigger.
- **Chart heading:** Newsreader SemiBold, 58 px, capitals. What the chart is about, above its icon.
- **Step name:** Newsreader SemiBold, 40 px, capitals. Sold, sent back, postage.
- **Number:** Newsreader Bold, 70 px. Straight under its step name.
- **Title plate:** Gupter Bold, 92 px, capitals. Dark words on white, one plate per line, first seconds only.

## Shot types

1. **The title plates.** Two white plates across the chest say what the video is about. Captions run underneath.
2. **The chart.** Heading, icon, then a column of steps joined by arrows, down the middle of the frame.
3. **The icon in the hand.** One icon sits on the raised palm, with its number below.
4. **The icon row.** Small icons fill a row, one for each thing in a list.
5. **Side by side.** Two icons, one each side of the head, compare two results.
6. **The last words.** The chart is gone. One short line, much bigger than the captions.

## Motion and pacing

The camera never moves. Chart parts fade up on the word that names them and stay until the point is made.

- **The title plates.** First frame: The title is there from the very first frame, so a paused thumbnail makes sense. Second plate: It slides out from under the first in 0.3 s. Or show both from the start. Captions: Spoken words run below the plates, swapping about every 0.9 s. Clear: The plates go on the first cut, after about 2.5 s.
- **One arrow, all the way down.** Heading: The name and icon fade up from a slight blur in 0.16 s. Step: Each step name fades up, then its number, on the word that says it. Arrow: The arrow grows down to the next step in just under half a second. Travel: There is only one arrowhead. When the next step starts it slips under the label and carries on, leaving a plain line behind.
- **The icon in the hand.** Catch: As the hand comes up, the icon fades in on the palm. Follow: It is pinned to the palm frame by frame. If the hand drops out of shot, the icon waits, then the hand catches it again. Number: The number sits under the icon and moves with it. Hand-off: It leaves the hand and glides to the middle in 0.6 s, where it heads up the next chart.
- **A row that fills up.** Row: Each spoken reason adds one icon, about every half second. Leave the middle space for the last one. No labels: The caption names each icon as it lands, so the row needs no words. Pick: Dim every icon but the middle one, the one that matters, in 0.35 s. Answer: The arrow drops from the row to the number.
- **The comparison.** Sides: One icon appears each side of the head, on the word that names it. Numbers: Each number follows its icon, within the same spoken line. Tip: One sinks and the other rises, in about half a second. Time it to a tilt of the head, or let the raised hands carry the icons. Hold: Both stay still while the caption gives the result.
- **The last words.** Clear: The chart is gone, so there is only a face and a caption. Bigger: The key line jumps in about 1.6 times bigger, with no animation. Velvet: End with the dark velvet rising to fill the frame in 0.6 s. Name: The product name fades up, with one last small arrow.
- **Pacing:** a chart is up for about 60% of the video and can hold for 30 seconds, as long as it keeps growing. Captions swap about every 0.9 s.

## Sound

- **Voice:** leads everything. Bring in each step on the word that names it.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Find the two to four steps first, and the one line worth remembering. Then two columns: what the speaker says, and which part of the chart appears. Every spoken number must match the chart. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The chart spends no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real numbers.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Numbers.** Put my words, numbers and times into the scenes in `kit/vf.js`. Draw any new icon as a plain white shape in `SVG`. For the icon in the hand, find the palm in each frame of my footage and put it in `HAND`.
8. **Build** each move from `kit/vf.js`, each caption on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the eyes or mouth, the arrow never crosses a label, no clipped words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do bring in each step on the word that names it.
- Do keep the whole chart on screen until the point is made.
- Do use one arrowhead, and let it travel.
- Do keep the chart narrow, so the face and hands stay clear.
- Do film further back than usual, in a dark top if you can. It leaves room for the chart.
- Do leave the bottom 250 px empty, where apps put their buttons.
- Don't slide, bounce or spin the chart in. It only fades.
- Don't add a second colour to the chart.
- Don't put more than four steps in one chart.
- Don't show a caption and a chart number that disagree.
- Don't move the camera while the chart is up.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Velvet Flow
format: 9:16, 1080 x 1920, 25 fps
colour:
  marks: "#FFFFFF"
  velvet: "#130C1D"
  fold: "#2C1F40"
  plate-text: "#241B30"
  glow: "rgba(214,196,255,.55), 5px"
  under-shadow: "rgba(18,10,30,.8), 8px, then a wide soft one"   # keeps white readable on light clothes
type:
  caption: Instrument Serif, 100px, tracking -2.4px     # free, Google Fonts
  last-words: Instrument Serif, 160px
  heading: Newsreader SemiBold, 58px, capitals          # free, Google Fonts
  step: Newsreader SemiBold, 40px, capitals
  number: Newsreader Bold, 70px
  plate: Gupter Bold, 92px, capitals                    # free, Google Fonts
layout:
  speaker: { top 1400px of the frame, face centred, chin near 780px }
  velvet: { fades in from 1070px, solid from 1395px }
  caption: { baseline 948px over the chart, 1050px with no chart, 1318px under the title, centred, one line }
  chart: { centred on x 540, heading 1062px, icon 1134px, then a step every 170px }
  icon: 108px, 84px in a row, 170px on the hand
  side-by-side: { x: 112 and 930, icon 124px }
  empty-zone: below 1670px
moves:
  fade-up: { 0.16s, from 7px blur, no slide }
  arrow: { 0.46s, line 7px, head 36 x 26px, one head for the whole chart }
  row: { one icon about every 0.5s }
  dim: { to 32%, 0.35s }
  hand-icon: { pinned to the palm, frame by frame }
  tip: 0.55s
  velvet-rise: 0.6s
  captions: hard swap, about every 0.9s
speaker: { as filmed, on screen until the end card, hard cuts only }
pacing: { chart: about 60%, captions only: about 30%, longest chart: 30s }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/velvet-flow/) again and compare: every move in your video matches its clip there.
- Every number said or written matches the chart.
- There is only one arrowhead on screen at a time.
- An icon on a hand stays on the palm in every frame.
- No box, caption or mark covers the eyes or mouth.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
