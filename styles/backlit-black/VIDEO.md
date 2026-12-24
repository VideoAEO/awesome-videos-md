# Backlit Black video style

A phone or app launch on pure black. Huge, flat, dark words land one at a time while a pool of white light slides behind them, throwing rays past their edges. Between the words, a 3D phone turns out of the dark to face you, and answers grow out of the ask bar on its screen. A ring of coloured light opens the film, a light searches a wall of tiny feature lines, and a backlit mark closes it. The style is silent.

## At a glance

| | |
|---|---|
| **Good for** | Launches of phone apps, assistants and consumer tech, feature round-ups and teasers, 15 seconds to 2 minutes. |
| **Not good for** | Long explainers, talking-head videos and soft, friendly brands. |
| **Best audience** | New users and press, on a launch post, YouTube, X or a home page. |
| **Pros** | Looks like a big-budget phone launch with no image or video model. The phone is a real 3D model. |
| **Cons** | Works in short beats only: no room for long sentences. Rendering the phone takes about 20 to 30 minutes on an ordinary computer. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/backlit-black
```

Then open and look at every image in `styles/backlit-black/reference/` and pull a few frames from `styles/backlit-black/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/backlit-black/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write every on-screen word from my content, scene by scene, and show it to me as text. The style is silent, so there is no spoken script unless I ask for a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, silent, as "Build steps" describes. Add a voice or music only if I asked for one. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| The phone in 3D | **Blender**, run from Python with the `bpy` package (`kit/phone3d.py`). No window and no graphics card needed | Required, free |
| Words, light, ring, feature wall and phone screens | **Python** with skia-python, OpenCV and NumPy, starting from `kit/` | Required, free |
| Joining the scenes | ffmpeg | Required, free |
| Fonts | Anton and Inter (in `kit/fonts/`) | Included, free |

No image model, video model or sound tool is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), three to six short word beats (one to three words each), one or two things a user asks and what comes back, and 2 to 4 screenshots of my app (1000 px wide or more) to redraw | Brand colours, 20 to 60 short feature lines for the wall |
| Social short | Product name and three short word beats | A logo, one question and answer |

**General vibe (no screenshots):** a social short can use clean made-up phone screens. Never show made-up features or figures as if they were real ones about my product. A promo always needs my real screens; redraw them as vectors in `kit/ui.py` so the text stays sharp.

**Does not make:** long explainers, talking-head videos or testimonials. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up assistant called "Ovenna". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the ring opening, a word landing, the headline, the phone, the answer card and the mark filling with light |
| `kit/` | The code for all six moves and the 3D phone | Start from this code. Change the words, screens and mark; keep the timing, easing and light |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and my screens, not our assistant and its parcel.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the words on two or three lines and let the phone fill more of the frame. Sizes below are for 1920x1080.
- **Black.** Pure `#000000` behind everything. Every word and screen seems to switch on.
- **Backlit words.** Flat capitals, no bevel and no gradient. The part the light hasn't reached is dark grey `#26272A` with a very fine brushed grain. A soft pool of white light, about a quarter of the word's width, sits behind the letters. Near it the letters turn white `#F4F5F8`, their edges get a 2 px bright rim, and rays spill past them: slightly cool `#9FB4E8` above, slightly warm `#C99A78` below. Part of the word is always in the dark.
- **Ring of light.** Four see-through sheets of fine lines, blue `#3D6BFF`, orange `#FF5A3C`, pink `#FF4F96` and cyan `#3CCDE1`, added together so they burn white where they cross. This is the only colour outside the phone.
- **The phone.** A made-up rounded slab with petrol metal edges `#4FA9B4` and black glass. Large soft lights at the sides and above, none in front, so only the edges catch light. Never copy a real phone.
- **The screen.** Drawn separately as vectors and fitted to the glass, so text stays sharp at any size.
- **Answer cards.** Smoke glass `#1C1E24` over the ask bar: two short lines and one live picture (a route that draws itself, a bar chart).
- **Feature wall.** Three columns of tiny capitals, `#5A5B60`, lit only where the light passes.
- **The mark.** White, lit from behind, the product name under it.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Beat words:** Anton capitals, 1010 to 1560 px wide when they land (53 to 81% of the frame).
- **Two-line stack:** Anton capitals, about 380 px tall a line, 86% of the frame width.
- **Feature wall:** Anton capitals, slightly spaced, 30 px, 58 px between lines.
- **Answer text:** Inter SemiBold, about 80 px in the close shots. White first line, softer second line.
- **Ask bar:** Inter Medium, about 60 px in the close shots.

## Motion and pacing

- **Ring:** starts edge-on, so it looks like a line, tilts open in about 1 second (slow, fast, slow), breathes, then tips back and shrinks to a spark in 0.7 seconds.
- **Word beat:** each word falls from 11 times its size to its place in 0.17 seconds, then shrinks to 80% over the rest of its time while the light slides across behind it. Each gets 0.8 to 1.7 seconds. The next word flies in front with no gap.
- **Phone:** rises out of the dark in 0.9 seconds and turns from 38 degrees to face us in 1.5 seconds, fast at first. The screen wakes on the way. Then the camera pushes to the bottom of the screen in 1 second with motion blur.
- **Answer:** the question types at 24 characters a second and a thin coloured line lights the bar. The little ring spins for about 0.3 seconds. The card grows out of the bar in 0.46 seconds, its two lines arrive 0.09 seconds apart, then the picture draws.
- **Feature wall:** the columns slide past each other and slow to a stop in 1.55 seconds. The light settles on one line, the rest go dark in 0.33 seconds, and that line grows into the headline in 0.58 seconds.
- **Close:** a two-line stack holds for 2 seconds, then the mark appears as a thin outline, the light circles behind it in 1.7 seconds and fills it to white, the name rises in, and everything holds for about 2 seconds.
- **Pacing:** bursts of backlit words (1.4 to 3.7 seconds) between phone scenes (2.5 to 13 seconds). End on a long, quiet hold on the mark.

## Sound

None. The example and the style are silent. Do not add music, effects or a voice unless I ask. If I do ask for a voice, fit the word beats to it and keep everything else as described.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a three-beat line in one to three words a beat, one headline for the feature wall plus 20 to 60 short feature lines, one or two questions with their two-line answers, a two-line closing stack, then the product name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the screen it shows, the length. Save it as `storyboard.md`.
3. **Cost check.** This style spends no credits. Say so, and say the phone takes 20 to 30 minutes to render once.
4. **Screens.** Redraw my screenshots as vectors in `kit/ui.py`: the home screen, the ask bar and one card per answer.
5. **Sheet.** Render one frame per shot (`python3 moves/beat.py check 40`), number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Phone.** Render it once with `phone3d.py` (see `kit/README.md`). Changing the words or screens later does not need a new render.
7. **Moves.** Adapt the files in `kit/moves/`: `ring`, `beat`, `wall`, `glide`, `answer`, `close`. Each draws one exact moment with `render(t)`; the words and timings are at the top. Look at a few stills of each before rendering all of it.
8. **Join** with `assemble.py`.
9. **Deliver.** One silent MP4 at the size I chose, 30 fps, H.264. Tell me what it cost.

## Do's and don'ts

- Do keep the background pure black, so every word and screen seems to switch on.
- Do keep the letters flat and dark, and let the light behind them do the work.
- Do keep the light moving the whole time a word is on screen.
- Do use one to three words a line, two lines at most. Land them fast, then let them drift.
- Do show the product on a real-looking 3D phone with sharp, made-up screens.
- Do end on a long, quiet hold on the mark.
- Don't add bevels, chrome or gradients to the letters. It looks cheap at once.
- Don't light a whole word evenly. Part of it should always be in the dark.
- Don't put backlit words on a coloured or busy background.
- Don't put any colour in the word scenes beyond the faint cool and warm spill.
- Don't copy the example's assistant, words or phone screens. Copy the look.

## Style values

```yaml
style: Backlit Black
format: 16:9
background: "#000000"
word:
  font: Anton, capitals, flat, no bevel
  unlit: about 15% grey, fine brushed grain
  edge: 2 px bright rim, brightest near the light
  light: one soft white pool behind the word, about a quarter of its width
  spill: bloom plus rays from the pool, slightly cool above, slightly warm below
  land: from 11x to 1x in 0.17 s (ease out)
  drift: to 80% by the end of the hold
  hold: 0.8 to 1.7 s, straight swap to the next word
ring:
  colours: ["#3D6BFF", "#FF5A3C", "#FF4F96", "#3CCDE1"]
  build: 4 see-through sheets of 64 fine lines each, added together
  open: from edge-on to 24 degrees in 1.0 s
  close: back to edge-on and down to a spark in 0.7 s
phone:
  model: Blender, rounded slab, petrol metal, black glass
  light: large soft lights at the sides and above, none in front
  rise: 0.9 s; turn: 38 to 0 degrees in 1.5 s, ease out
  screen: drawn separately as vectors and fitted to the glass, so text stays sharp
  push: to the bottom of the screen in 1.0 s, motion blur on
answer:
  type: 24 characters a second
  card: smoke glass "#1C1E24", grows out of the ask bar in 0.46 s
  text: two lines, Inter SemiBold, 0.09 s apart
  picture: one live drawing per answer (route, bars)
feature-wall:
  text: Anton capitals, 30 px at 1080p, 3 columns, 58 px line gap
  slide: slows to a stop in 1.55 s, middle column runs the other way
  grow: chosen line to 81% of the frame width in 0.58 s
close: two-line stack for 2 s, then the light circles the mark in 1.7 s, then a 2 s hold
sound: none
render: Blender Cycles on CPU for the phone only; everything else in Python, under 1 s a frame at 1080p
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/backlit-black/) again and compare: every move in your video matches its clip there.
- The background is pure black, with no grey haze and no banding round the light.
- The light is moving the whole time a word is on screen, and part of the word is always dark.
- Words drift smoothly and never shake (see "Nothing ever shakes" in `playbook.md`).
- The phone's screen sits exactly inside the glass in every frame, and its text is sharp.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end.
