# Dash Weave video style

A full screen of red and amber blur shrinks to a sun on off-white grid paper. Then a sentence is broken up and scattered over the paper, with small 3D objects on grey squares around it. Square blocks switch on one by one and wash the paper away with a blurred colour field woven from tiny dashes, where one big 3D object turns. Then black: a glowing orb with thin rings opens into a green blur with frosted glass panels, and a line of light folds into cards and the name.

## At a glance

| | |
|---|---|
| **Good for** | Launches of assistants, agents and tools that take over a job, 25 to 60 seconds. |
| **Not good for** | Long tutorials, serious news and videos with a person talking. |
| **Best audience** | Buyers and owners of small teams, on a launch page, YouTube, X or LinkedIn. |
| **Pros** | Tells a problem and an answer without a voice. The objects come from your customer's own trade. No image or video model needed. |
| **Cons** | The lines must be short, and every object has to be modelled or cut out. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/dash-weave
```

Then open and look at every image in `styles/dash-weave/reference/` and pull a few frames from `styles/dash-weave/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/dash-weave/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. Also ask whether I want a voice-over (this style works with music only). If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the on-screen lines from my content, plus the spoken script if I asked for a voice, and show them to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words and music, plus a voice or sound effects only if I asked for them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D objects, and this style depends on them) | Required |
| Small objects and the big ones | **Blender** through its Python module (`pip install bpy`), starting from `kit/obj.py` and `kit/hero.py` | Required, free |
| Paper, words, woven field, orb, glass | One web page filmed frame by frame in headless Chrome, starting from `kit/film.html` and `kit/field.js` | Required, free |
| Your product | Screenshots you send, redrawn as glass panels | Made-up panels in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Inter Tight font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), two questions or jobs your customers bring you, four things the product handles, and 1 to 3 product screenshots (1600 px wide or more) | Brand colours, cut-out photos of your own products (PNG, 1000 px or more) |
| Social short | None in the general vibe: one problem and one answer | A logo |

**General vibe (no screenshots):** a social short can use made-up panels that only carry words. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, explainer, thought leadership, testimonial, tutorial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up assistant called "Latchlow" that answers a shop's messages at night. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second through each move |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the shrinking sun, the landing words, the block wipe, the paper return, the opening orb and the folding cards |
| `kit/` | The code for every scene | Start from this code. Change the words, objects, panels and cards; keep the timing and the woven field |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words, my product and objects from my customer's trade, not our cake, bicycle, till and name.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the words in a zigzag and keep three or four objects.
- **Paper.** Off-white `#F1F0EC` with a faint grid, one line every 102 px at 1080p. Everything sits on that grid.
- **Objects.** Small, clean 3D models on `#DFDFE0` squares of one to four grid cells. Each tilts a little and spills over the edge of its square. About six per question and up to ten in the last paper scene, in very different sizes. Let one large object run off the edge of the frame. Real colours, soft studio light, no shadow on the paper. One tiny square is filled with moving colour instead of an object.
- **Woven field.** A soft, slowly moving blur of five colours, covered by an 18 px grid of marks. The mark changes in slow-moving bands: a dot, a short dash, a long dash, an upright dash, then black upright dashes in a few patches near the top and bottom edge, never behind the big object.
- **Big object.** One 3D object on the field, about two thirds to three quarters of the frame high, black or white, turning in and stopping at an angle, and doing one thing. A frosted glass pill with a short capital label sits beside it and overlaps its edge a little.
- **Orb.** A glowing ball of cream, yellow and coral blur on pure black, with a warm edge on one side and a cool one on the other, and thin grey rings moving out.
- **Glass.** Frosted panels with a thin light rim over a dark green, gold and pale blue blur with long diagonal streaks. No dashes here.
- **Cards.** Four tall cards on black, each with its own gradient, one line icon, one word and one short line.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter Tight (free, Google Fonts), weight 430 to 460, letter spacing -0.028em. Card titles 520. No bold, no second font. Lettering printed on a 3D object, such as a sign or a receipt, may use its own font.
- **Scattered words:** 112 px at 1080p, four to seven words, each about one grid row higher or lower than the last. Vary the path: a zigzag across the middle in one scene, steps down the frame in the next.
- **Field line:** 120 px, white, centred.
- **Closing line:** 66 px, white on black.
- **Chat:** 46 px, labels 28 px.
- **Name:** 190 px.

## Motion and pacing

- **Opening.** Full-screen warm field with one white line. A circle closes in 0.8 seconds and leaves paper around it, with one word on each side. The sun then drops out of frame.
- **Scatter.** Words arrive 0.15 to 0.2 seconds apart, letters 0.022 seconds apart. Each object's grey square opens from its centre in 0.55 seconds. Everything keeps growing by about 1.4% a second.
- **Block wipe.** Grid squares switch on in a random order from right to left: black dots first, then full woven colour. At the same time the paper scene slides left in 0.95 seconds, fastest in the middle, and the big object rides in from the right.
- **Big object.** Turns about 95 degrees in 1.15 seconds, part of it before it is in frame, slowing down, then does its one thing (our till opens, our printer prints). The label types itself.
- **Return.** Paper squares close back over the field in 0.42 seconds, covering the object too.
- **Turn to black.** The last paper scene shows all the objects together, then dark blue squares rise from the bottom and fade to black.
- **Orb.** Comes up in about a second and swells about 5% on each beat. A circle of green blur opens from behind it in 0.6 seconds, and the ball shrinks to become the chat picture.
- **Glass chat.** Panels open from one side in under half a second and the words type in. The last panel drops open and ends with a tick drawing itself.
- **Closing line.** Words come into focus from a blur one by one. A light traces a rounded frame, which shrinks into a card in 0.85 seconds while the words blur away.
- **Cards to name.** The other cards slide in out of the dark, hold for about two seconds, squash into one bright bar, and the bar sweeps right to leave the name behind it.
- **Pacing.** Paper and colour swap every 1.5 to 3 seconds in the first half. The chat holds for five to six seconds.

## Sound

One warm electronic track carries the film. Pick it before you animate anything.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** 100 to 120 beats a minute. Use `styles/dash-weave/sounds/music.ogg` (120, already in this folder) unless I ask for a new one. It stays muffled for six seconds and then opens up: put the first blue field on that moment.
- **Sound effects:** none by default. If I ask for them, keep them soft and few: a click per word, a swish per wipe.
- **Mix:** -14 to -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as short on-screen lines: an opening line, the two words beside the sun, two questions or jobs in my customer's own words (four to seven words each), one line that says nobody is there to do them, one line for the orb, a label for each of the two big objects, a question, an answer and an order slip for the chat, a closing line, four card words with a short note each, and the name with one line under it. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beats.** Find the track's beat and the moment it opens up. List the scenes with their start times, and save it as `storyboard.md`.
3. **Objects.** List about six objects per question and two big ones. Model them, render them small and show them together.
4. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
5. **Sheet.** Film one still per scene, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** the small objects once each, and every frame of the two big ones.
7. **Film** every frame with `shot.py` (see `kit/README.md`), then **join** with `assemble.py`.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put the problem on paper and the answer in colour.
- Do use small objects that people in that trade would know at once.
- Do let each object spill over the edge of its grey square.
- Do keep words and squares on the same grid, so the mess still looks planned.
- Do make the 3D object do one thing: open, print, turn.
- Do slow down after the orb. Give the chat time to be read.
- Don't put a line longer than seven words on paper.
- Don't use bold type or a second font. Only lettering printed on a 3D object, like a sign or a receipt, can differ.
- Don't fade between scenes on paper. Use the blocks.
- Don't make the colour field a flat fill. It needs the blur and the dashes.
- Don't cover the words with objects.
- Don't add a grey square behind the big 3D object.
- Don't copy the example's words, objects or name. Copy the look.

## Style values

```yaml
style: Dash Weave
format: 16:9, 30 fps
colour:
  paper: "#F1F0EC"        # grid lines #E6E5E1, every 102px at 1080p
  square: "#DFDFE0"
  ink: "#0E0E0E"
  field-blue: ["#2E6E66", "#4C93CB", "#1E5C96", "#5DA3D8", "#6F7A48"]
  field-sun: ["#D8262B", "#F2562A", "#F7A33C", "#8C2246", "#EFB088"]
  field-green: ["#12300F", "#3C7F37", "#A9CFE6", "#16381A", "#C9A21E"]
  orb: ["#FFE98A", "#FFF4C4", "#FF7A5C", "#FFC163", "#D9A2F0"]
  black: "#000000"
type:
  font: Inter Tight       # free, Google Fonts
  scattered: { weight: 440, size: 112px at 1080p, tracking: -0.028em, words: 4-7 }
  field-line: { weight: 450, size: 120px at 1080p }
  closing-line: { weight: 440, size: 66px at 1080p }
  chat: { weight: 430, size: 46px at 1080p }
  name: { weight: 460, size: 190px at 1080p }
weave:
  cell: 18px at 1080p     # dot, short dash, long dash, upright dash, black upright dash
  colour: white 34-95%, black in slow patches near the top and bottom edge
  block: 102px            # one grid square
motion:
  word: { letters: 0.022s apart, words: 0.15-0.2s apart }
  object: { square: 42% to 100% in 0.55s, ease: out, then grows 1.4% a second }
  block-wipe: { time: 0.9s, order: random, right to left, dots first }
  slide: { time: 0.95s, ease: in-out }
  object-turn: { time: 1.15s, ease: out, about 95 degrees, part of it before it is in frame }
  paper-return: { time: 0.42s }
  circle-shrink: { time: 0.8s, ease: in-out }
  orb-open: { time: 0.6s, ease: in-out }
  panel: { time: 0.4-0.55s, ease: out, from one side }
  frame-to-card: { time: 0.85s, ease: in-out }
pacing: { paper and colour swap: about every 1.5-3s, chat: 5-6s, black: 9-10s }
sound:
  music: { 100-120 bpm, warm electronic, opens up on the first field }
  sfx: none
  master: { loudness: -14 to -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/dash-weave/) again and compare: every move in your video matches its clip there.
- The first blue field arrives when the music opens up.
- Every scattered sentence can be read in order before the blocks take it away.
- No object covers a word, and the frame is never empty between scenes: start the next line's first word while the last scene is still leaving.
- The dashes stay sharp at full size. If they shimmer, line them up to whole pixels.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
