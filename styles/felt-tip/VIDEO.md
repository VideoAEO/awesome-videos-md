# Felt Tip video style

A presenter talks to camera, and a black marker draws what they mean in the white space beside them. Labels are written in rough capitals, simple objects and stick figures appear stroke by stroke, and a green loop goes round the one that matters. Some points get a full white page of drawings or a chart drawn live. A plain white strip slides open to explain a hard word.

## At a glance

| | |
|---|---|
| **Good for** | Teaching a business idea, comparing options or explaining a framework. YouTube videos from 5 to 20 minutes, with one speaker. |
| **Not good for** | Product demos full of screens, brand films and videos with no speaker. |
| **Best audience** | Founders, operators and marketers who want the idea in plain words. |
| **Pros** | Easy to follow, because every point gets a quick drawing. The drawings are made in code, so there are no image credits to buy. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar), and each drawing has to be planned to match the script. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/felt-tip
```

Then open and look at every image in `styles/felt-tip/reference/` and pull a few frames from `styles/felt-tip/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/felt-tip/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the drawings timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. A plain white wall is best |
| Drawings, loops, charts and cards | HTML canvas filmed in Chrome, starting from `kit/ft.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Shantell Sans, Inter and Archivo | Free |

No image or video model is needed for the drawings. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, real figures for a chart |
| Thought leadership | The idea in one sentence, two or three examples, and presenter footage as above | A logo |

**General vibe:** draw made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 90%, alone or beside the drawings, not 20%. If an AI presenter for that long costs too much, use more full pages and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up helper called "Quennock". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (31 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the drawings and words; keep the pen, the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 31 seconds, so it is busier than a real video.

Copy the look, not the content: use my drawings and my words, not our emails, hammock and chart.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the presenter in the lower half and the drawings above.
- **Page.** Pure white, with nothing on it but the drawings. No paper texture, no grid.
- **Presenter, white wall.** Full frame, with the drawings straight on the wall at each side.
- **Presenter, any other room.** In a square window with a marker outline, in the middle of a white page. Leave at least a fifth of the width free on each side.
- **Footage.** Exactly as filmed: no colour change, no dark corners. A slow push-in of about 1% a second is fine.
- **Pen.** Black, 10 to 12 px wide at 1080p, round ends, the width a little uneven. Outlines only, no shading. Once drawn, a line never moves.
- **Colours.** Page white `#FFFFFF`: every page and margin. Marker black `#0A0A0A`: drawings, headings, outlines. Loop green `#2B8A3A`: loops, underlines, the good end. Pen red `#8A1414`: the bad end of a chart. Pen blue `#1238C8`: chart notes, curve and numbers. Card black `#050505`: the note card.

### On-screen type (set in code)

- **Page heading:** Shantell Sans ExtraBold, 90 to 125 px. Black, tilted, often with a green underline.
- **Drawing labels:** Shantell Sans Bold, 60 to 80 px. Black, one to three words.
- **Chart notes:** Shantell Sans SemiBold, about 57 px. Blue, each with a number in a ring.
- **Opening words:** Archivo Expanded, heavy, about 156 px. White with a soft shadow, over the presenter.
- **Definition and note card:** Inter, 40 to 50 px. Black on white, or white on black.
- **Marker capitals:** every letter is a capital, the first letter of a word full size and the rest about 80%. Tilt headings 1 to 4 degrees.

## Shot types

1. **Big opening words.** The hook in heavy white type, low over the presenter, with the key word looped in green.
2. **The full page.** No presenter. Small drawings fill a white page around one question.
3. **Definition strip.** The presenter keeps talking while a white strip explains one term in one plain sentence.
4. **Hand-drawn chart.** Black axes, a green top and a red bottom, a blue curve with numbered notes, and a green loop on the answer.
5. **Drawings in the margins.** The presenter in the middle, one drawing on each side.
6. **Note card.** The line worth remembering, white on black, beside the presenter.

## Motion and pacing

- **Big words land one by one.** Words: Each word fades in over about 0.1 s. In a real video, time each one to the voice. Hold: The words stay put while the picture behind them cuts to a closer view. Loop: A green loop circles the word that matters in about 0.4 s.
- **A page fills with drawings.** Heading: The question is written first, in about 0.45 s, then underlined. Drawings: Each label and drawing takes about 0.85 s, and a new one starts every 0.65 s. Loops: Only three of the six get a green loop, so they stand out.
- **A definition slides open.** Strip: The white strip opens empty from the left in about 0.3 s. Words: The term and its sentence rise into place 0.2 s later. In a real video the strip stays for 4 to 10 s. Leave: The words roll up and the strip closes, all in about 0.4 s.
- **A chart is drawn live.** Axes: Two black strokes with arrowheads, in about 0.6 s. Ends: Green for good, red for bad. Curve: One blue stroke in about 0.75 s, then the numbered notes. Answer: The title is written and underlined, then a green loop lands on the answer.
- **Drawings appear beside the face.** Left: The label is written in 0.45 s and the drawing follows. Right: The second one starts as soon as the first is done. Swap: The right-hand drawing is wiped at once and a new one is drawn in its place. Loop: Green goes round the happy ending only.
- **A note card fills word by word.** Card: A black card fades in beside the presenter in 0.2 s. Words: One word every 0.15 s, each fading up from a few pixels below. Break: A short pause between the two sentences.
- **Cuts:** hard cuts only, about one every 7 seconds. Get to the first drawing within the first 20 seconds.
- **Presenter:** in view for about 90% of the video, alone or beside drawings.

## Sound

- **Voice:** leads everything. Draw each thing as its name is said.
- **Music (optional):** very quiet, under the first 40 seconds only, then fade it out.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is drawn (a label of one to three words and one simple object). Mark the few that get a green loop, any word that needs a definition strip, and the one line for the note card. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The drawings spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each label on the word it names.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped words, no shaking lines.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do draw the thing as you say its name, not before.
- Do leave empty white space on both sides of the presenter for the drawings.
- Do loop only what matters: one loop per drawing at most, and leave most drawings without one.
- Do keep each label to one, two or three words.
- Do explain any odd term in one sentence on the white strip.
- Do wipe an old drawing before you draw its replacement.
- Don't cover the face with a drawing or a card.
- Don't let the lines wobble or shake after they are drawn.
- Don't shade or colour in the drawings. Black outline only.
- Don't use green, red or blue as decoration. Each has a job.
- Don't tidy the lines up. A slightly uneven stroke is the point.
- Don't copy the example's drawings, words or name. Copy the look.

## Style values

```yaml
style: Felt Tip
format: 16:9, 30 fps
page: "#FFFFFF"
ink: { marker: "#0A0A0A", loop-and-good: "#2B8A3A", bad: "#8A1414", chart-notes: "#1238C8" }
presenter:
  white studio: full frame, drawings go straight onto the wall
  any other room: square window with a marker outline on a white page
  footage: as filmed, slow push-in ~1% a second
type:
  marker: Shantell Sans      # free, Google Fonts
    heading: { weight: 760, size: 90-125px at 1080p, tilt: 1-4deg }
    label: { weight: 760, size: 60-80px at 1080p }
    case: all capitals, first letter 100%, the rest 80%
  text: Inter                # free, Google Fonts
  opening: Archivo           # free, Google Fonts, width 112, weight 860, 156px at 1080p
strokes: { drawing: 10-12px at 1080p, loop: 8-12px, ends: round, width varies ~15%, still once drawn }
motion:
  write-label: { time: 0.35-0.45s, letter by letter, left to right }
  draw-picture: { time: 0.7-0.85s, strokes overlap ~45% }
  green-loop: { time: 0.3-0.4s, overshoots its own start }
  swap: old drawing gone in one frame, new one drawn in its place
  definition: { open: 0.3s, words rise: 0.2s, close: 0.4s, stays: 4-10s }
  note-card: { fade: 0.2s, one word every 0.15s }
  opening-words: { fade: 0.1s each, on the voice }
  cuts: hard cuts only
pacing: { cut: ~7s, presenter on screen: ~90% }
sound:
  voice: leads
  music: optional, very quiet, first 40s only
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/felt-tip/) again and compare: every move in your video matches its clip there.
- No drawing, word or card covers the face.
- Every drawing starts on the word it stands for.
- Lines stay still once drawn.
- Green is only on what matters.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
