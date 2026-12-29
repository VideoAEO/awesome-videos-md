# Pigment Dome video style

One ranking, told in watercolour. Circles fill with wet paint, sink through a black line to become domes, swap places and grow into the forecast. A drawing opens inside one dome, a whole place gets painted over another, and the last ranking drains to grey before the ones that matter stack up. Warm white paper, plain ink words, one font. The paint is made in code, so it costs nothing.

## At a glance

| | |
|---|---|
| **Good for** | YouTube and website videos of 1 to 3 minutes that rank things and show how the order changes: markets, survey answers, costs, reasons people call. |
| **Not good for** | App demos, fast promos and topics with no numbers. |
| **Best audience** | Business viewers and curious people who like data but not spreadsheets. |
| **Pros** | Warm and easy to remember. The paint is made in code, so it needs no image tool, and new numbers are quick to swap in. |
| **Cons** | Needs real numbers with a source. Close numbers are hard to tell apart by size, so every dome needs its label. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pigment-dome
```

Then open and look at every image in `styles/pigment-dome/examples/keyframes/` and pull a few frames from `styles/pigment-dome/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pigment-dome/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content and my numbers, and beside each line write which shape, number or drawing is on screen and what moves. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the paint, numbers and labels timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Paint, domes, words and movement | **Python** with NumPy, SciPy, OpenCV and Pillow, starting from `kit/pd.py` | Required, free |
| The small ink icons | Google Chrome with Playwright, starting from `kit/icons.py` | Free. Or leave the icons out |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the font Montserrat | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | Three to ten items with two numbers each (now and next, or last year and this year), and where the numbers come from | One detail about the biggest mover, a logo, brand colours |

**General vibe:** the ranking must use my real numbers and names, with the source under the last ranking. If I only want to see the look, use made-up ones and write "Made-up numbers" on the ranking.

**How much face:** none. This style has no presenter.

**Does not make:** product demo, promo, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up help desk called "Quillmoor". Every number is invented.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (40 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the numbers, words, icons and drawings; keep the paint, type and timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my numbers and words, and my own mark in the corner, not Quillmoor or its questions.

## Look

- **Frame.** Made for 16:9 at 30 frames a second. For 9:16, stack the ranking in two or three rows, each with its own line.
- **Paper.** Warm white with a light grain, behind everything.
- **Paint.** Two or three flat washes of one colour, torn edges, a few dry white flecks near the rim. Where two shapes cross, the paint multiplies like real ink.
- **Size is area.** Radius is the square root of the number. Never compare by height.
- **One colour each.** An item keeps its paint colour from the first circle to the last dome.
- **One black line.** The domes sit on it, names go under it, numbers go above the domes.

- **Paper** `#F7F7F3`: every background.
- **Ink** `#111111`: words, the ground line, title strips.
- **Red** `#E44F31`: late parcels in our example.
- **Blue** `#5D9EE7`: refunds.
- **Gold** `#E9AC22`: logins.
- **Green** `#3FA55B`: returns.
- **Violet** `#7458C3`: sizing, the one that grows most.
- **Teal** `#68BCBC`: billing.

### On-screen type (set in code)

- **Opening number:** Montserrat ExtraBold, 400 px. Filled with paint, one colour per digit.
- **Big result:** Montserrat Bold, 200 px. One per video. Ours is 4.4x.
- **Title strip:** Montserrat Medium, 44 px. White capitals on a black strip.
- **Number, close up:** Montserrat SemiBold, 78 px. Above the dome. Counts as the dome grows.
- **Number, in the row:** Montserrat SemiBold, 50 px. Above each dome.
- **Name:** Montserrat SemiBold, 34 px in the row, 54 px close up. Capitals, under the line.
- **Callout:** Montserrat Bold, 38 px. White, with a name and a share, on a thin line.

## Shot types

1. **The painted number.** The headline number fills with paint over loose washes of colour.
2. **The row of circles.** Six circles of paint, small to large, each with a small ink icon.
3. **The ranking.** The circles become domes on one black line, with a name and a number each.
4. **One dome, close up.** One dome fills the frame. A white ring shows where it started.
5. **The drawing inside.** A simple ink drawing on the paint, with short white labels.
6. **The painted scene.** A place painted over the dome, with the same line as its ground.

## Motion and pacing

Paint spreads fast and settles slowly. Only one thing moves at a time, and the ground line stays on screen when the picture changes.

- **Circles fill with paint.** Spread: Paint soaks out from inside each circle in 1.3 to 1.8 s, with a torn wet edge until it meets the rim. Order: A new circle starts every 0.5 s, small to large. Camera: Starts about 3 times closer, then pulls back over 3.5 s, so each new circle is a surprise. Icon: A small ink icon grows in the middle as the paint starts.
- **The ranking swaps places.** Swap: Domes slide past each other in 1.2 s. Where two cross, the paint mixes like real ink. Preview: The new size appears first as a pale dome. Fill: The pale dome turns solid in 0.7 s. Ring: Last year's size stays behind as a white ring. Use a dashed ring for a dome that shrank.
- **One dome grows.** Zoom: The camera moves in for 1 s, and the other domes fade out. Shrink: The dome drops to last year's size. Grow: It swells to its new size in 1.7 s, fast then slow, and the number counts with it. Result: The answer lands beside it in big type, just as the counting stops.
- **A drawing opens inside.** Draw: The outline draws itself in 0.8 s, in one thin ink line. Shade: The inside of the drawing goes 13% darker, so it lifts off the paint. Callouts: White lines and labels, 0.3 s each, with a new one every 0.16 s. Order: The label sits next to the thing it names, so nobody needs a key.
- **A place gets painted in.** Slide: The next dome slides in along the line in 0.9 s. Paint: The scene soaks in over 1.2 s. The sky comes first, then the containers from the middle out. Ground: The black line stays on screen and becomes the ground. Leave the dome: The dome stays in view behind the scene, like a sun.
- **Drain it, then stack it.** Drain: The domes that don't matter turn grey in 0.5 s. The colour that stays is the point. Slide: The three that matter slide together in 0.8 s. Stack: Stack them inside one new dome, to scale, so the total is something you can see. Leave: The picture spins and blurs away in 0.45 s, back to loose paint.
- **Pacing:** a new picture about every 5 to 6 seconds, with almost no hard cuts. Slide along the line, cover the change with paint, or spin out in a quick blur.

## Sound

- **Voice:** leads everything. Start the paint as its name is said, and finish the growing on the number.
- **Music (optional):** quiet and light, about 17 dB below the voice.
- **Sound effects:** none needed. If you want some, a soft brush or water sound under each fill.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my numbers first and find the biggest mover. Then two columns: what the voice says, and which shape, number or drawing is on screen. Every spoken number must match the screen. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The picture spends no credits. Tell me the cost of the voice, if I use one.
4. **Stills.** One finished still per shot, made with the kit and my real numbers.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Make or get the voice. Get the time of every spoken word.
7. **Paint and icons.** Run `kit/paint.py` and `kit/icons.py`, with one paint colour and one icon per item.
8. **Numbers.** Put mine into `ROWS` in `kit/pd.py`, and scene lengths into `TIME`. Every dome is drawn to scale from there.
9. **Build** each move from `kit/pd.py`, each one on its spoken words. Draw my own subject in place of the shirt and the harbour.
10. **Render** with `kit/pd.py`, join with ffmpeg and add the voice.
11. **Check** a frame every half second: nothing over a label, no dark text on dark paint, no jumps between scenes.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do draw every dome to scale: twice the number is twice the paint.
- Do give each item one colour and keep it all the way through.
- Do keep the ground line on screen when the picture changes.
- Do leave a ring where the dome used to be.
- Do zoom in on one dome at a time.
- Do say where your numbers come from on the last ranking.
- Don't compare domes by height. Compare the area.
- Don't put a long name inside a small dome. Put it under the line.
- Don't rank more than ten things.
- Don't put small dark text on paint. Use bold white, and keep the dry white flecks away from it.
- Don't use made-up numbers in a real video.
- Don't add a second font, gradients or shadows.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Pigment Dome
format: 16:9, 1920 x 1080, 30 fps
colour:
  paper: "#F7F7F3"          # warm white with a light grain
  ink: "#111111"            # words, line, title strips
  paint: ["#E44F31", "#5D9EE7", "#E9AC22", "#3FA55B", "#7458C3", "#68BCBC"]   # average of each paint
  ring: "#FFFFFF"           # last year's size
paint:                      # made in code from noise, no image files
  look: two or three flat washes per colour, torn edges, darker where one dried
  dry-brush: white flecks near the rim, on one or two sides
  overlap: multiply         # two paints mix where they cross
  size: area to scale, radius = k x square root of the number
type:                       # free, Google Fonts
  font: Montserrat
  title-strip: Medium 44px, capitals, white on ink, at 96px from the left and 70px from the top
  number-row: SemiBold 50px
  number-close: SemiBold 78px
  name: SemiBold 34px in the row, 54px close up, capitals
  result: Bold 200px
layout:
  ground-line: 5px, full width, at 740px in the row and 872px close up
  names: under the line
  numbers: above the dome
motion:
  fill: 1.3s to 1.8s, a new circle every 0.5s
  sink-to-dome: 0.8s
  swap: 1.2s, slow-fast-slow
  pale-to-solid: 0.7s
  zoom-to-one: 1.0s
  grow: 1.7s, fast then slow, the number counts with it
  draw-outline: 0.8s
  callout: 0.3s, 0.16s apart
  paint-a-scene: 1.2s
  drain-to-grey: 0.5s
  spin-out: 0.45s, 34 degrees, blurred
cuts: almost none, slide along the line or cover with paint
sound: calm voice, quiet music about 17 dB below it, no effects needed
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/pigment-dome/) again and compare: every move in your video matches its clip there.
- Every number said matches the screen, and the source is under the last ranking.
- Domes are to scale: twice the number is twice the paint.
- Each item keeps one colour from start to end.
- No small text sits on dry flecks or on paint it can't be read against.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
