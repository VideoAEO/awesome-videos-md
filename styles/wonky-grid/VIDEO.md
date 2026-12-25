# Wonky Grid video style

A scruffy, funny talking-head style built around one crooked hand-drawn chart. Each square of the chart is a chapter. Two clashing label stickers name the chapter, then sit in the corner over the presenter. Captions are typed in yellow computer letters, sketchbook drawings flick past beside the face, and brush lettering gets shown far too close.

## At a glance

| | |
|---|---|
| **Good for** | Advice that fits in a chart: what to do by situation, budget or time. Funny, personal YouTube videos from 8 to 20 minutes. |
| **Not good for** | Product demos, formal company news and anything that has to look neat. |
| **Best audience** | People who follow a person, not a brand, and like a bit of mess. |
| **Pros** | The empty squares keep people watching, and the chart gives a long video a clear shape. No drawing skill needed: everything is drawn in code. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar), and a lot of small cuts. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/wonky-grid
```

Then open and look at every image in `styles/wonky-grid/reference/` and pull a few frames from `styles/wonky-grid/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/wonky-grid/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** First turn my content into a chart of three or four rows and about three columns, and show me the chart. Then write what the presenter says, square by square, and beside each line write what is on screen. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the chart, stickers and captions timed to it, quiet music if I want it, and a soft click on each sticker, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam |
| Chart, stickers, captions, drawings and lettering | HTML canvas filmed in Chrome, starting from `kit/wg.js` and `kit/art.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script (it should fit in a chart), and presenter footage (1920x1080 or larger, or an AI avatar) | Photos of your own sketchbook, a logo |

**General vibe:** make up the drawings and the jokes. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 80%, alone or beside a page, not 20%. If an AI presenter for that long costs too much, use more full pages and say what the video loses.

**Does not make:** product demo, promo, testimonial, social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style: a silly guide called "Talking to strangers" for a made-up deck of cards called "Mumblet". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the chart, words and drawings; keep the line, the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 33 seconds, so it is busier than a real video.

Copy the look, not the content: use my chart, my words and new drawings, not our strangers.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, put the presenter in the lower half and the chart or page above.
- **Presenter.** Full frame, or about half of the frame beside a page. Exactly as filmed: no colour change, no dark corners, crops only.
- **Chart.** One chart for the whole video. Crooked black lines on light aqua paper, with a soft light moving slowly across. Each row owns one bright colour, and its squares are paler tints of it.
- **Lines.** Crooked, but still. Nothing shakes once it is on screen.
- **Black.** Only the caption strip and the panels beside the face slice.
- **Colours.** Caption yellow `#F4EE4E`: every typed caption. Paper aqua `#D8FBF6`: chart paper, light side. Paper blue `#8CC0D2`: chart paper, shaded side. Sky `#57B6FF`: row 1. Pink `#FF8CC6`: row 2. Lime `#BFE036`: row 3. Tomato `#FF6A4D`: row 4. Header amber `#FFD666`: column headings, three steps. Ink `#111014`: chart lines, drawings, lettering. Sketch paper `#E4E1DC`: sketchbook pages.

### On-screen type (set in code)

- **Captions:** Share Tech Mono, about 90 to 110 px. Yellow, small soft shadow, typed on.
- **Chart headings and notes:** Nanum Pen Script, Caveat Brush, about 60 to 90 px. Black, slightly turned.
- **Squares:** Sofia Sans Extra Condensed Bold, about 45 px. Black, two short lines.
- **Column stickers:** VT323, about 150 px. Pixel letters on a bevelled bar.
- **Row stickers:** A different font each: Fascinate Inline, Oleo Script, Rubik Bubbles, Creepster, about 120 to 145 px. White with a stepped shadow.
- **Step tags:** Poiret One, about 112 px. Thin letters on a flat bright tag.
- **Lettering pages:** Sedgwick Ave Display, Jim Nightshade, Kolker Brush, Pirata One, Finger Paint, Rock Salt, Caveat Brush, any size. Black brush ink with patchy shading.
- **End card:** Libre Baskerville, 54 and 150 px. A plain serif, for one calm moment.

## Shot types

1. **Face and chart.** The home shot. The chart fills nearly half of the frame and the presenter talks beside it.
2. **Chapter card.** No face. The chart glows in the colour of the chapter, and two stickers name the square.
3. **Stickers in the corner.** The same two stickers, smaller, stay over the presenter so you know which chapter this is.
4. **Face and drawing.** A sketchbook page on one side, the presenter on the other, a caption in a black strip.
5. **Whole page.** A ring-bound page on a wooden table, seen from above, with a slow push in.
6. **Face slice.** A narrow strip of face between two black panels full of typed words.

## Motion and pacing

- **The chart colours itself in.** Each row name gets its colour as it is said, 0.6 to 2 s apart, with a quick marker-style wipe of about 0.3 s. Then the pale squares fill, a whole column at a time, about 0.5 s apart. The title gets its hand-drawn frame last.
- **Two stickers name the chapter.** Hard cut from the face to the chart on a dark, slowly moving backdrop, for 2 to 2.5 s. The edge of the chart glows in the colour of the row and the last answer appears in its square. Two stickers pop on, about 0.4 s apart, with a small bounce of 0.2 s. Hard cut back to the face, with the same stickers at about 60% size in the corner for 5 to 8 s.
- **Captions are typed like an old computer.** Cut to a closer shot, then type one or two words per line beside the face, about 25 letters a second. The whole caption fades in 0.4 s. For a punchline, shrink the picture to a slice of face and fill both black panels with the same two words, about 60 letters a second. Always the same yellow.
- **A new drawing every half second.** Hard cut to a new page every 0.5 s, as if flicking through a sketchbook. The split line jumps left or right with every page, and the caption stays in place. End on the whole sketchbook page for about a second.
- **Brush lettering, too close.** A strip of the page shares the frame with the face and jumps from phrase to phrase every 0.7 s. Then the full page on the table for about 1 s with a slow push in of about 5%, then one phrase that fills the frame. The ink is patchy grey inside the black.
- **Tags count the steps.** One flat tag per step, on the word, about 1 s apart, with no movement. Earlier tags stay, so the list builds round the face. Every tag has its own odd colour pair and thin letters. The picture cuts closer or wider between tags while the tags hold still.
- **Cuts:** hard cuts only, about one every 1.9 seconds. Many are only a closer or wider crop of the same talking shot.
- **Chapter card:** every time a new square starts, about every 15 to 50 seconds.

## Sound

- **Voice:** leads everything, recorded close to the microphone.
- **Music (optional):** quiet, about 15 dB under the voice. Stop it now and then for a joke.
- **Sound effects:** a soft, short click as each sticker lands. Nothing else.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Chart and script.** Write the chart first: a title, three or four rows, about three columns, and an answer of two to four words for each square. Then the script, one part per square, with what is on screen beside each line. Show me both and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types. Give each row its own colour, typeface and sticker shape.
3. **Cost check.** The graphics spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each row, sticker, tag and caption on the word it names. Draw new sketches for my topic.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped words, no shaking lines.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do build the video around one chart, and come back to it for every chapter.
- Do give every row its own colour, typeface and sticker shape, and keep them all the way through.
- Do draw badly on purpose: crooked lines, odd faces, uneven boxes.
- Do cut hard, and change the crop when you cut.
- Do keep every caption the same yellow and the same font.
- Do leave the stickers in the corner after the chapter card, so viewers know where they are.
- Don't make the stickers match. They work because they clash.
- Don't let drawings, text or stickers wobble once they are on screen.
- Don't cover the face with a sticker or a tag.
- Don't use smooth slides and fades between shots.
- Don't fill the whole chart at the start. The empty squares are what keep people watching.
- Don't copy the example's drawings, words or name. Copy the look.

## Style values

```yaml
style: Wonky Grid
format: 16:9
presenter: { full frame, or 45-55% of the frame beside a page, footage as filmed, crops only }
chart:
  paper: { light: "#D8FBF6", shade: "#8CC0D2", soft light drifts across }
  lines: { ink: "#111014", width: 6-13px at 1080p, crooked, never shaking }
  rows: ["#57B6FF", "#FF8CC6", "#BFE036", "#FF6A4D"]
  squares: row colour at 20%, 36%, 54%, left to right
  headings: ["#FFE9B0", "#FFD666", "#FFBC2E"]
type:
  caption: Share Tech Mono, "#F4EE4E", 90-110px
  chart: Nanum Pen Script, 60-90px
  square: Sofia Sans Extra Condensed Bold, 45px
  column-sticker: VT323, 150px, bevelled bar
  row-sticker: a different free display font per row, stepped shadow
  step-tag: Poiret One, 112px, flat tag
motion:
  cuts: hard
  row-fill: 0.3s, one per spoken word
  column-fill: 0.4s
  chapter-card: { length: 2-2.5s, sticker-pop: 0.2s, gap: 0.4s }
  corner-stickers: { size: 60%, hold: 5-8s }
  typing: { caption: 25 letters/s, wall of words: 60 letters/s }
  caption-out: fade 0.4s
  drawing-burst: 0.5s per page, split line moves each time
  page-push: 5% over 1s
pacing: { average cut: ~1.9s, chapter card every 15-50s }
sound: { voice close, music about 15 dB under it, soft clicks on stickers, final mix about -14 LUFS for YouTube }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/wonky-grid/) again and compare: every move in your video matches its clip there.
- No sticker, tag or caption covers the face.
- The stickers in the corner always name the current square.
- Lines and stickers stay still once they are on screen.
- Every caption is the same yellow and the same font.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
