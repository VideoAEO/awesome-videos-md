# Halftone Hand video style

A friendly launch film drawn in ink. It starts with a shop printer spitting out small jobs until they fold into a mountain. A big halftone hand pulls the whole mess away, and more hands set small round helpers in a row. Then short headlines and work scenes take turns: a giant helper wipes the line on, and the helper gets the job done. One tug on a cord turns the off-white page to navy in a single frame. The camera steps back from one lit window to a whole street of helpers, they fly into a moon, and the logo closes it.

## At a glance

| | |
|---|---|
| **Good for** | Launching AI agents, automations or software that takes small jobs off people, in 35 to 70 seconds. |
| **Not good for** | Luxury brands, physical products, talking-head videos. |
| **Best audience** | Busy teams and small businesses, on a launch page, YouTube, LinkedIn or X. |
| **Pros** | Friendly and easy to follow. Everything is drawn in code with free tools, so any part can change. Renders in under a minute. |
| **Cons** | Playful, so it can feel light for a serious subject. New hand poses take a few tries. |

You are building a finished video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/halftone-hand
```

Then open and look at every image in `styles/halftone-hand/reference/` and pull a few frames from `styles/halftone-hand/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/halftone-hand/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the short headlines and the words inside the work scenes from my content, plus a spoken script only if I want a voice, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code; the example was made on Claude Opus 5.6) | Required |
| Hands, helpers and every scene | **HTML canvas in Chrome**, starting from `kit/film.js` | Required, free |
| Rendering frames | **Node.js** with Playwright (`kit/render.mjs`) | Required, free |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Sound effects | None by default. The music and the cuts carry it | With **ElevenLabs** connected you can ask for custom ones |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Encoding and mix | ffmpeg, the Inter font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), and two or three real jobs the product does | Pictures of your own characters, brand colours, screenshots to copy the wording from |
| Explainer | The idea in one sentence and the three steps it takes | A logo |
| Social short | Product name, a logo and one job it does | A date or offer for the last line |

**General vibe (no product):** an explainer can use a made-up shop. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, thought leadership, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up set of shop helpers called "Fennick".

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (38 s, 16:9, with music) | Watch it first, start to end. Step through the wipes and the day-to-night cut frame by frame |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments caught halfway | The target for the rush, the grab, the toss, the boxes, the clock and the tug |
| `kit/` | The code for every scene | Start from this code. Change the helpers, the jobs and the words. Keep the ink, the dots and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our shop.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the helpers in a column and set headlines on two or three lines.
- **Page.** Off-white paper `#F4F4F2` with nothing on it but the one thing that matters.
- **Ink.** Black `#0B0B0C` outlines, 14 px on hands, 6 to 9 px on small objects. Flat shapes, round line ends, a hard ink edge down and to the right instead of a soft shadow.
- **Hands.** Big, cut off by the frame edge, pale grey filled with black halftone dots on a 45 degree grid. The dots grow towards the shaded side. Five poses are in the kit: pinch, open, press, toss and ring. Each hand does one clear thing and leaves.
- **Helpers.** A coloured disc with a white line doodle and two dot eyes. One colour each, used for its badge, speed lines, replies and tape. The doodle is redrawn slightly eight times a second and blinks.
- **Objects.** Printers, boxes, shelves, clocks: white, ink outline, a patch of halftone on one side. A few may have a small face.
- **Night.** Navy `#070B3A`. Lit windows are pale yellow `#FFE9AE`. The gold helper glows; nothing else does.
- **My brand.** Swap the helper colours for my brand colours, and the paper and navy for my light and dark if I have them. Keep the ink.

### On-screen type (set in code)

- **Font:** Inter SemiBold (free, Google Fonts), or my brand font if it is a plain sans.
- **Headline:** about 150 px at 1080p, letter-spacing -0.032em, three to five words, a full stop only when it is a sentence. It pops in from 82% size, goes slightly past full size and settles in 0.4 s.
- **Bubbles and labels:** 34 to 48 px. Real, short lines a customer would write.

## Motion and pacing

- **The list prints faster than anyone can work.** Steady: One job every half second, each fed out in 0.2 s. Rush: The feed runs away until the words are streaks. Follow: The camera chases the strip down to the floor in 0.8 s. Fold: The paper folds into 22 layers in under two seconds while the counter races to 904.
- **A hand pulls the whole mess away.** Grab: The hand comes down in 0.4 s and dips once as it takes hold. Yank: The strip and heap shoot up out of the frame in about 0.4 s, top layer first. Line: The headline grows from 82 percent, goes slightly past full size and settles in 0.4 s.
- **Hands put the helpers in a row.** Pinch: One hand comes down from the top corner, sets a helper down and lets go. Push: One finger pushes the next one down into line. Toss: An open palm throws the third, which spins into place in 0.6 s. Rhythm: A new hand about every half second, and each leaves in 0.4 s.
- **A giant helper leaves the headline behind.** Cross: The helper crosses the whole frame in about 0.7 s. Reveal: The words appear along the path it has just passed. Trail: Broken speed lines in its own colour follow it and run out. Hold: The line sits alone for about 0.7 s.
- **The count climbs, then drops to zero.** Rush in: Questions pop up every quarter second, then race past as the counter runs from 4 to 46. Replies: The helper hops down the list and answers four, one every quarter second. Blur: The rest scroll past in half a second. Zero: The last answer types itself and the counter turns green.
- **Every box behind the helper is shut.** Run: The helper runs along each shelf and swings round the end to the next. Shut: Flaps drop and blue tape rolls down, a new box every 0.14 s. Hop: Each box jumps a little as it closes. Clear: 15 boxes in about two seconds, then the shelves sit still for a beat.
- **Helpers run round the clock.** Drop in: The clock grows from nothing and settles in about 0.4 s. Race: Three helpers shoot round the rim, then ease to a steady run in about a second. Trail: Their speed lines bend with the rim and shorten as they slow. Line: The headline pops up inside the clock face.
- **One tug turns day to night.** Tug: A hand takes the gold helper hanging on a cord and pulls it down, like a lamp. Cut: At the bottom of the pull the page turns navy in one frame, and the helper starts to glow. Pull back: The camera steps back three times, 0.45 s each, as window after window lights up. Gather: About 140 helpers leave their windows and fly into a crescent moon in about a second.
- **Pacing.** The mess for 9 seconds, then a 1.5 second headline and a 3.5 to 4.5 second job, again and again, then night. Cut on the beat. For a longer video, add jobs rather than slowing down.
- **Motion blur.** Average 18 moments across half a frame wherever something moves fast. The kit does this.

## Sound

Quiet at first, then a bright steady beat. The music does the work.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** use `sounds/music.ogg` (120 beats a minute, already fitted to the example's 38 seconds) unless I ask for a new one. Put every cut on a beat.
- **Steps:** about -33 dB for the first 3 seconds, -25 when the mess speeds up, -19 when it is pulled away, full level when the helpers arrive.
- **Sound effects:** none, unless I ask for them.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the pile of small jobs (12 or more real ones), a three-word line that hands it over, a line that introduces the helpers, one headline per job (three words), what happens in each job, a line about never stopping, a question and answer for the day-to-night cut, and an end line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
3. **Helpers.** Draw one badge per job, with a doodle and a colour. Show them to me together.
4. **Stills.** Change `kit/film.js` to my words, helpers and work scenes, then make one still per scene with `kit/shot.mjs`.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Watch it move** in `kit/watch.html` and fix the timing first.
7. **Render** every frame with `kit/render.mjs` (see `kit/README.md`).
8. **Voice,** if there is one, in one take with word timings. Fit the scene lengths to it.
9. **Mix and encode** with ffmpeg.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do leave the page empty round the one thing that matters.
- Do give each helper one colour and use it for its badge, lines and tags.
- Do redraw the doodles slightly about eight times a second, so they feel hand-drawn.
- Do bring hands in from the edges, and let each one do one clear thing.
- Do start slow and quiet, so the helpers feel like relief.
- Do turn day to night in one frame, with no fade.
- Don't add gradients or 3D to the paper scenes. Ink, dots and flat colour are enough.
- Don't give the helpers big faces. Two dots for eyes will do.
- Don't write long headlines. Five words is plenty.
- Don't keep the hands on screen all the time. Three short scenes are enough.
- Don't copy the example's shop, helpers, words or name. Copy the look.

## Style values

```yaml
style: Halftone Hand
format: 16:9, 30 fps
colour:
  paper: "#F4F4F2"
  white: "#FFFFFF"
  ink: "#0B0B0C"
  helpers: { blue: "#4B7BEC", red: "#EC6A4A", green: "#3E9F74", gold: "#F3B93C" }
  night: "#070B3A"
  night-outline: "#CDD0DE"
  window: "#FFE9AE"
type:
  font: Inter SemiBold      # free, Google Fonts
  headline: { size: 150px at 1080p, letter-spacing: -0.032em, words: 3-5, centred }
  card: { size: 34-40px, second line: 27px }
hands:
  outline: { colour: ink, width: 14px }
  fill: { base: "#E9E9E6", dots: ink, grid: 11.5px at 45 degrees, dot radius: 1.5-4px, bigger towards the shadow }
helpers:
  badge: { shape: disc, radius: 86-94px, outline: ink, thick ink edge down-right: 13px }
  doodle: { white shape, ink line, two dot eyes, redraw: 8 a second, blink: every 2.3s }
  speed-lines: { rows: 3, broken, same colour as the badge }
moves:
  print: { one job every 0.5s, feed: 0.2s, then a runaway rush }
  heap: { layers: 22, time: 1.75s, camera follows down: 0.8s }
  yank: { grab: 0.4s, pull: 0.42s, layers leave 0.01s apart, top first }
  headline-pop: { from: 82%, past full size, settles: 0.4s }
  hands: { a new hand every 0.5s, in: 0.45s, out: 0.4s }
  giant-wipe: { cross: 0.72s, hold: 0.7s }
  tape-boxes: { one every 0.14s, helper runs along the shelves }
  clock-run: { helpers circle the ring, fast in, then slow }
  replies: { one every 0.25s, then the rest in 0.5s }
  day-to-night: 1 frame, at the bottom of the tug
  night-pull-back: { steps: 3, each: 0.45s, windows light up from the middle out, then gather: 1.1s }
pacing: { problem: 6s, headline: 1.5s, job scene: 3.5-4.5s, night: 5s, total: 35-70s }
sound:
  music: { bright, steady beat, 120 bpm, quiet start, cuts on the beat }
  final mix: { loudness: -15 LUFS, loudest peak: -1.5dB }
voice: none (optional)
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/halftone-hand/) again and compare: every move in your video matches its clip there.
- Every headline stays on screen, complete, for at least 0.7 seconds.
- No hand or helper covers a word for more than a moment, and no two hands tangle.
- Each question and its reply match.
- Day turns to night in one frame.
- Every cut lands on a beat.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every fact about my product came from me.
- The final file plays from start to end with sound.
