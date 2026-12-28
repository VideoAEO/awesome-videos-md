# Darkroom Chart video style

A vertical short that explains one idea with charts. A speaker asks a question in white boxes, then one pink line glows on dark slate. The camera pushes in on the gap, the chart divides into six small ones, one lights up while the rest dim, and two lines swap places. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 30 seconds to 2 minutes that explain a trend, a survey or your own data. |
| **Not good for** | App demos, stories and topics with no numbers. |
| **Best audience** | Buyers and teams who scroll on a phone and trust a clear chart. |
| **Pros** | One set of numbers carries the whole video. Every chart is made in code, so there are no image credits to buy. |
| **Cons** | Needs real numbers over time, split into two to six groups. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/darkroom-chart
```

Then open and look at every image in `styles/darkroom-chart/examples/keyframes/` and pull a few frames from `styles/darkroom-chart/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/darkroom-chart/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content and my numbers, and beside each line write which chart is on screen, what it does and any white box. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the charts, boxes and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Charts, boxes and captions | HTML canvas filmed in Chrome, starting from `kit/dc.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone. Or leave the speaker out and put the question on the slate page |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Barlow and Newsreader | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | One set of numbers over time, the same numbers split into two to six groups (a spreadsheet is enough), and where they come from | Footage of a person talking (1080x1920 or larger, or an AI avatar), a second set of numbers to compare, a logo |

**General vibe:** the charts must use my real numbers, with the source under the chart. If I only want to see the look, use made-up numbers and write "Made-up numbers" under every chart.

**How much face:** recommend about 25% for this style, in short visits of 1 to 9 seconds.

**Does not make:** product demo, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up data desk called "Tallyroom". The numbers are invented. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the numbers, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my numbers and words, and my own mark in the corner, not Tallyroom, its tally mark or its quiet hours.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the grid three across and two down, and keep the title on the left.
- **Speaker.** Full frame, exactly as filmed: no colour change, no dark corners. Two crops, 100% and 112%, with hard cuts between them.
- **Bottom fifth.** Leave it empty. Apps put their buttons there.
- **Colour jobs never change.** Pink is the line the story is about. Teal is what you compare it with.

- **Slate** `#252931`: middle of the page.
- **Deep slate** `#1A1E24`: edges of the page.
- **Hot pink** `#F5054F`: the main line, and the gap (see-through).
- **Teal** `#1CC8E8`: the line you compare with.
- **Label white** `#FFFFFF`: boxes behind big words, chart titles.
- **Ink** `#0C0D10`: words in the white boxes.
- **Axis grey** `#8D9097`: numbers, years, small print.
- **Grid line** `#363B45`: thin lines behind the chart.

### On-screen type (set in code)

- **Question box:** Newsreader Bold, 82 px. Two short lines, typed on over the speaker's chest.
- **Rule box:** Newsreader Bold, 62 px. The answer, beside the line it explains.
- **Tag:** Newsreader Bold, 38 px. A few words in the empty space under one small line.
- **Closing box:** Newsreader Bold, 66 px, small line 30 px. The takeaway, over the speaker's chest.
- **Chart title:** Barlow Medium, 54 px. Says what is measured, in white. With two lines it is SemiBold at 58 px, and the coloured words say which line is which.
- **Caption:** Barlow SemiBold, 42 px. One short line in a dark box, until the end card.
- **Numbers beside the chart:** Barlow Regular, 32 px, 26 px in small charts. Grey, never bold.

## Shot types

1. **The question.** The speaker fills the frame. A question types on in white boxes, below the chin.
2. **One line.** One chart on an empty page. Title at the top, caption near the bottom.
3. **The marked gap.** The space between the lines is filled pink, and a band shows when it happened.
4. **The grid.** Six small charts, two across and three down, all with the same scale.
5. **One chart lit.** One small chart stays bright, with a white tag under its line. The rest dim.
6. **The close-up.** The camera is in tight on the part that matters, with the reason in a white box.

## Motion and pacing

The camera moves about once per idea, for a little over a second. It picks up quickly, then lands softly. Between moves the camera is still.

- **The question over the face.** Box: A white box opens and the letters type into it. It takes about a second. For a faster feel, use 0.4 s. Second line: The next line gets its own box, straight under the first. Closer: On the next sentence the picture jumps about 12% closer, with no zoom in between. Clear: The boxes stay on the chest, away from the mouth.
- **One line, then push in.** Rise: The empty chart fades in and lifts about 35 px, in 0.6 s. Draw: The line takes about 2.2 s to draw, left to right. Push: The chart grows about 1.4 times in 1.4 s. The title stays put, so it can always be read. Gap: The space between the line and the old trend fills pink while the camera lands.
- **The marker that opens.** Marker: One dashed line rises from the bottom of the chart in 0.6 s. Open: It splits in two: a second dashed line slides out and leaves a pale band. Label: Two words at the foot of the band say how long it lasted. Hold: Everything stays still while the caption makes the point.
- **One chart becomes six.** Shrink: The big chart shrinks into the first space of the grid in 1.4 s. Divide: Copies slide out of it one step at a time: across, then down, then down again. No chart crosses another's labels. Bend: Each copy bends into its own numbers in 0.9 s. Same scale: Every small chart uses the same scale, so they can be compared at a glance.
- **Light one, dim the rest.** Dim: The other charts drop to 20% in 0.8 s. Tag: A white tag types on under the lit line, inside its own chart. Slide: The light moves on, and the page slides so the lit chart sits higher. Order: Show the worst one first, then the one that beat the trend.
- **Two lines swap places.** Draw: Both lines draw together in about 2 s. Fill: The space between them fills pink while the pink line is behind. Close-up: The chart gets about twice as wide in 1.4 s, onto the point where the lines swap back. Reason: A dashed marker rises and a white box names the cause.
- **Pacing:** charts for about 70% of the video, the speaker for about a quarter. A chart can hold for up to 20 seconds as long as one thing on it changes.

## Sound

- **Voice:** leads everything. Start each move on the word that needs it.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my numbers first and find the one surprise. Then two columns: what the speaker says, and which chart is on screen. Every spoken number must match the chart. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The charts spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real numbers.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Numbers.** Put mine into `T`, `MEET`, `Y0` and `Y1` in `kit/dc.js`. Start the scale at zero.
8. **Build** each move from `kit/dc.js`, each caption on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the eyes or mouth, no label on a line, no clipped words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do show one chart and make one point at a time.
- Do keep the same scale on every small chart.
- Do colour the words in the title to match the lines.
- Do say what changed first, then show why in a white box.
- Do keep one short caption on screen until the end card.
- Do leave the bottom fifth of the frame empty, where apps put their buttons.
- Don't add a third bright colour.
- Don't move the camera while a tag or box is typing.
- Don't put more than six small charts on a phone screen.
- Don't cover the line with its own label.
- Don't use made-up numbers in a real video. Name your source under the chart.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Darkroom Chart
format: 9:16, 1080 x 1920, 25 fps
colour:
  page: { middle: "#252931", edge: "#1A1E24" }   # soft round fade
  main-line: "#F5054F"
  compare-line: "#1CC8E8"    # dashed when it is a trend
  gap-fill: "rgba(245,5,79,.27)"
  box: "#FFFFFF"
  box-text: "#0C0D10"
  caption-box: "rgba(15,17,21,.82)"
  axis: "#8D9097"
  grid: "#363B45"
type:
  boxes: Newsreader Bold     # free, Google Fonts
  everything-else: Barlow    # free, Google Fonts
  question: 82px
  rule: 62px
  closing-box: 66px, small line 30px
  tag: 38px
  title: 54px, 58px with two lines
  caption: 42px
  axis: 32px, 26px in small charts
layout:
  side-margin: 90px
  mark-and-series: { y: 212px, square: 88px }
  title: { y: 446px }
  chart: { x: 150, y: 620, w: 790, h: 500 }
  grid: { columns: 2, rows: 3, chart: 350 x 165px, row-step: 278px }
  caption: { y: 1478px, centred, one line }
  empty-zone: below 1550px
line: { width: 6px, 9px pushed in, 5px small, glow: about 2x the width, round ends }
moves:
  camera: { 1.2-1.5s, fastest about a third in, long soft landing }
  chart-in: { fade and rise 36px, 0.6s }
  line-draw: 2.2s
  gap-fill: 0.8s
  marker: { rise 0.6s, slide open 0.9s }
  split: { shrink 1.4s, copies across then down, about 0.45s apart, bend to own numbers 0.9s }
  spotlight: { others to 20%, 0.8s }
  boxes: { letters typed, 25-40 a second }
  captions: hard swap
speaker: { as filmed, crops: [100%, 112%], hard cuts only }
pacing: { charts: about 70%, speaker: about 27%, longest chart stretch: 20s }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/darkroom-chart/) again and compare: every move in your video matches its clip there.
- Every number said or written matches the chart, and the source is under it.
- All small charts share one scale, and it starts at zero.
- No box, caption or mark covers the eyes or mouth.
- Pink and teal keep the same job from start to end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
