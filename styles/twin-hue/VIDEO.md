# Twin Hue video style

One product in two finishes, cobalt and lilac, filmed like jewellery. It opens in the dark, close enough to see the machining, with narrow lights sliding along the metal. Then the camera snaps back, the room lifts from a deep shade of the product's own colour to a pale one, and there it is, whole. The two finishes meet, stack and pass each other, then the camera dives into the glass and the lamp comes on. There are no captions: the only words are set into the metal, until a plain end card says the name.

## At a glance

| | |
|---|---|
| **Good for** | Hardware launches, a new colour or a second size, 20 to 35 seconds. |
| **Not good for** | Software, tutorials, talking-head videos. |
| **Best audience** | Buyers, press and shop pages, on YouTube, a product page, X or an event screen. |
| **Pros** | Looks like a big hardware brand's film with free tools: no image or video model. Almost no words, so it works in any language. |
| **Cons** | Needs a 3D model of your product, or good photos to build one from. Slow to render: a bit over two hours for 23 seconds at 1280x720 without a graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/twin-hue
```

Then open and look at every image in `styles/twin-hue/reference/` and pull a few frames from `styles/twin-hue/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/twin-hue/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, the two colours to show and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the script from my content and show it to me as text. In this style the script is a shot list plus the few words on screen, and voice lines only if I want a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words and music (and a voice or sound effects only if I asked for them), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.



## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it models and lights the product, and this style depends on it) | Required |
| The product, light and camera | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| End card words, lamp glow, light grain | **Python** with NumPy and Pillow, `kit/comp.py` | Required, free |
| Your product in 3D | A 3D file you send (GLB, OBJ or STEP), or clear photos from every side with sizes | A made-up product in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Manrope font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, one short closing line, and the product itself: one 3D file, or 6 or more sharp photos (front, back, both sides, top, one close-up; 2000 px wide or more) with its real sizes, plus the two colours or sizes to show | A logo (SVG, or PNG 1000 px wide or more), one short spec to set into the metal |
| Social short | The same, cut to three or four moves | A logo |

**General vibe (no product files):** a social short can use a made-up object in the same style. Never pass a made-up object off as my product, and never change my product's shape, buttons or markings to suit a shot.

**Does not make:** product demo of software, tutorial, explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up pocket projector called "Orrin". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (23 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second through each move |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six fast moments caught halfway | The target for blur, backdrop lift, the flip, the dive, the lamp and the letters |
| `kit/` | The code for every scene | Start from this code. Change the product and the words; keep the lights, the lens lengths and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our projector.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. Set the size with `TH_SIZE` (see `kit/README.md`); the example is 1280x720, so render 1920x1080 for the final. For 9:16 or 4:5, move each camera back until the product fits, stand it upright, and move the end-card words above it in `kit/comp.py`.
- **Two finishes.** Cobalt `#2F5FC0` and lilac `#A9679F`, or my product's own two colours. Never a third.
- **Backdrop.** One flat colour, no props, no floor except on the end card. It is always taken from the product: `#3A263E` for dusk, `#F6E2F5` for lilac by day, `#C4D7FB` for cobalt by day, `#EAE9EE` when both share the frame.
- **Metal.** Satin faces, a slightly shinier side rail with fine brushing along its length, and thin polished edges that catch every light. Each finish keeps its own colour in the highlights: lilac goes pink-white, cobalt goes ice blue.
- **Light.** Large soft boxes with feathered edges, two fixed and one that travels. Leave one side dark. The brightest and darkest parts of the metal should be in the same frame.
- **Lens.** 75 to 105 mm, never wide. Shallow focus in close-ups, everything sharp when the whole product is shown.
- **Glass.** Black, with fine rings and three coloured reflections: ice blue, violet, aqua.

### On-screen type (set in code)

- **Font:** Manrope (free, Google Fonts).
- **In the metal:** SemiBold polished letters set into the product, one name and one short spec.
- **End card:** the name in SemiBold, about 126 px at 1080p, lower case, `#16141E`; one line under it in Medium, about 42 px. They sit in the empty half.
- **Nothing else.** No captions, labels or prices.

## Motion and pacing

- **Rail light:** about 3 seconds. The camera drifts round the edge and slows; two narrow lights travel about 135 degrees; it fades up from almost black in 0.9 seconds.
- **Dusk to day:** hold close for about 1 second, snap back to the whole product in about 0.35 seconds with motion blur, and lift the backdrop from dark to pale over 1 second, starting with the snap. A light then washes over the body.
- **Flip cut:** the product winds up for 0.2 seconds, the hard cut hides in the blur, and it rolls over and lands in 0.35 seconds while the second finish rises underneath. The lower one slides and turns out by 34 degrees in about 0.9 seconds.
- **Three-quarter turn:** the backdrop breathes from mid to pale in 0.9 seconds while the product turns slowly and one wide light crosses it.
- **Lens dive:** up out of the dark, about 0.7 seconds of drift, 1.1 seconds up and into the glass, 1 second inside while the reflections slide, then the lamp comes on and fills the frame with white in 0.7 seconds.
- **Name:** the two products pass each other, the camera pushes in to the lettering in 1.1 seconds, one light flips each letter from dark to bright, and every light fades out over 0.7 seconds.
- **End card:** the white from the lamp clears to an off-white room in 0.65 seconds, the name fades in over 0.55 seconds, the line 0.25 seconds later. One long light travels across both products for 3 seconds.
- **Pacing:** shots of 1.5 to 4 seconds, 20 to 35 seconds in all. Slow drift inside a shot, one fast move to leave it.

## Sound

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** steady electronic, 130 to 140 beats a minute, a quiet start. Use `sounds/music.ogg` unless I ask for a new one. Line the moment the beat comes in up with the first snap back, and put as many cuts on the beat as you can.
- **Sound effects:** none in the example, and none needed. If I ask for some, use one soft real swish on each snap, very quiet.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** This style has almost no words, so the script is a shot list: which finish is on screen, which detail each close-up shows, the words set into the metal, the name and the closing line. If I want a voice, write its lines beside the shots. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Model.** Build or import the product (`kit/product.py` shows how ours is made). Check it against my photos from four sides before lighting anything.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each scene and multiply.
4. **Stills.** `python kit/scenes.py <scene> <seconds> 50` renders single frames at half size. Make two per scene: one slow moment and one in the middle of the fast move.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** every scene with `python kit/scenes.py <scene> full` (see `kit/README.md`).
7. **Voice,** if there is one, in one take with word timings.
8. **Finish and join** with `kit/comp.py`, then `kit/assemble.py`. Line the beat up with the first snap back.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do take the backdrop colour from the product: a very dark shade first, a pale one later.
- Do move the light in every shot, even when the camera is almost still.
- Do start dark and close, and let people wait a second before they see the whole thing.
- Do hide the hard cuts inside a snap, a flip or a dive.
- Do put the only mid-film words on the product itself.
- Do make the beat land on the first snap back.
- Don't add a third colour. Two finishes are the whole idea.
- Don't put props, scenery or gradients behind the product.
- Don't write captions over the shots. The end card has the words.
- Don't light it evenly. Without one dark side the metal looks like plastic.
- Don't snap the camera more than once every few seconds.
- Don't copy the example's projector, name or line. Copy the look.

## Style values

```yaml
style: Twin Hue
format: 16:9, 25 fps
colour:
  cobalt: { light: "#6F9BE8", mid: "#2F5FC0", shade: "#0E1C4A" }
  lilac:  { light: "#E6BFE2", mid: "#A9679F", shade: "#3A2140" }
  backdrop:
    dusk: "#3A263E"        # the finish colour, very dark
    lilac-day: "#F6E2F5"
    cobalt-day: "#C4D7FB"
    pair: "#EAE9EE"        # both finishes together
  ink: "#16141E"
type:
  font: Manrope            # free, Google Fonts
  name: { weight: 600, size: 126px at 1080p, lower case, end card only }
  line: { weight: 500, size: 42px at 1080p }
  inlay: { weight: 600, polished metal, on the product itself }
light:
  boxes: 2 fixed soft boxes + 1 long one that travels
  sweep: 1.4-2.5s across the product
  backdrop-lift: 1s, dusk to day
camera:
  macro: 75-105mm lens, shallow focus, slow drift
  snap-back: 0.35s, close-up to whole product
  flip-cut: 0.2s wind-up, hard cut in the blur, 0.35s to land
  lens-dive: 1.1s in, then a slow turn
end-card: { lights up: 0.65s, name: 0.55s, line: 0.25s later, light travels: 3s, starts from the lamp's white }
pacing: { shots: 1.5-4s, total: 20-35s }
sound:
  music: { 130-140 bpm, quiet start, beat lands on the snap back }
  sfx: none
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/twin-hue/) again and compare: every move in your video matches its clip there.
- The product matches my photos or 3D file: shape, buttons, ports and markings.
- In every close-up there is a bright part and a dark part of metal in the same frame.
- The backdrop is one flat colour with no banding, and it matches the finish on screen.
- The letters set into the metal are readable at least once.
- The beat comes in on the first snap back.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every spec about my product came from me.
- The final file plays from start to end with sound.
