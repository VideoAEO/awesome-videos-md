# Glass Wafer video style

A chip builds itself on a pale blue sky. Loose pieces drift in, threads of light pull them together, a dark case grows round them like frost, and lines of light run out to wake up the clear product they belong to. The clear plastic turns into the finished product, which turns beside a short stack of words. At the end its layers lift apart in grey mist round the glowing chip. You can also open on the finished products and then go inside, as our example does.

## At a glance

| | |
|---|---|
| **Good for** | Launches of devices, hardware and anything with clever parts inside, 30 to 90 seconds. |
| **Not good for** | Tutorials, talking-head videos, jokes and quick social clips. |
| **Best audience** | Buyers, press and engineers, on a product page, YouTube or an event screen. |
| **Pros** | Looks like a big hardware launch with free tools: no image or video model. The words stay short because the light does the explaining. |
| **Cons** | Slow to render: about two hours for 35 seconds on a computer with no graphics card. A new product has to be modelled, which takes real work. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/glass-wafer
```

Then open and look at every image in `styles/glass-wafer/reference/` and pull a few frames from `styles/glass-wafer/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/glass-wafer/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scenes, and this style depends on them) | Required |
| The chip, the clear body and the finished product | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Chip surface, light, growing edges, words | **Python** with NumPy, SciPy, OpenCV and Pillow, starting from `kit/` | Required, free |
| Your product | Photos or drawings from three sides, or a 3D model (GLB, OBJ or STEP) | A made-up product in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Barlow font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), 3 or more product photos or drawings from different sides (1600 px wide or more) or a 3D model, the names of 2 or 3 parts, and one or two real figures for each | Screens to show on the product (1600 px wide or more), a brand colour |
| Explainer | The one device or system to explain, and the 2 to 4 parts that matter | A logo, sources for the facts |
| Thought leadership | The idea in one sentence and the parts it breaks into | A logo |

**General vibe (no assets):** an explainer or thought leadership can use a made-up chip whose blocks stand for the parts of the idea. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo of software, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up music sampler called "Ostrel Field" and its made-up chip "Ostrel Q4". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (35 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second through each change |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six changes caught halfway | The target for the threads, the flash, the frost edge, the burst, the skin edge and the lifting layers |
| `kit/` | The code for every scene | Start from this code. Change the chip layout, the product and the words; keep the light, the timing and the way surfaces grow |

The video in `examples/preview.mp4` is the source of truth for the look. Go by the video first, then the style's live page, then this file.

Copy the look, not the content: use my product, my parts and my words, not our sampler.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the words above the product and make the product fill the width.
- **Stage.** A pale blue sky, `#CBDCFB` at the top to `#DDE9FA` at the bottom, with one very soft brighter patch behind the product. Nothing else on it: no floor, no grid, no hard shadow.
- **Chip pieces.** Dense, engraved blocks in teal, blue, violet, lime and a little brass, each block with its own fine pattern. Give each piece a layout you can tell apart at a glance.
- **Case.** Near-black `#23242E`, softly rounded, one cut corner, rows of tiny silver parts.
- **Light.** White in the middle, warm gold `#FFBD61` in the glow. Thin lines and thin edges, never wide neon.
- **Clear body.** The whole product in thin see-through plastic with pale blue-grey parts inside. Bright at the edges, almost invisible face on. The chip is the only dark thing in it.
- **Finished product.** The same model in metal and matt black, lit by big soft lights, with bright screens.
- **Closing stage.** Grey mist, `#8E95A3` at the top to `#E8ECF1` at the bottom, with drifting fog low in the frame and three or four tiny rainbow glints.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Barlow (free, Google Fonts), colour `#080B14`.
- **Part name:** Bold, about 54 px at 1080p, centred above the chip.
- **Facts:** Medium, about 36 px at 1080p, one or two side by side under the name.
- **Side stack:** Bold title, 54 px, up to two lines, then two or three Medium facts at 35 px, left-aligned on the right of the product.
- **Closing name:** Bold, 57 px, above the open product, with one Medium line under it.

## Motion and pacing

- **Settle:** loose pieces start tilted 8 to 11 degrees and level out over 2 seconds, slowing all the way.
- **Threads:** thin cream lines grow from both sides of each gap in 0.7 seconds, then shimmer with tiny sparks.
- **Snap:** the gap closes in 0.35 seconds, getting faster. A white cross flares for 0.3 seconds, then thin gold cracks crawl to the edges for a second.
- **Spotlight:** the words fade in over 0.3 seconds, the block gets a white outline in 0.3 seconds, and a soft band of light crosses it in 1.4 seconds. One part at a time.
- **Frost growth:** white branches spread from the chip and from the outer edge in about 1 second. The dark case follows through the same branches in a little over 1 second, with a thin bright rim. The edge must branch: use `kit/frost.py`, never a straight wipe.
- **Tilt and burst:** the camera drops from straight above to about 22 degrees in 1.9 seconds while gold gathers under the front edge. Then a 0.2 second flash, a ring of dust, and lines of light that run out over 0.8 seconds, bend once and break into dashes.
- **Wake up:** start white and very close on the chip, pull back for 3.5 seconds. Bent lines of light grow over the clear parts with a bright bead running along each.
- **Skin:** the finished surface spreads from the middle in 1.9 seconds with a thin gold edge. Render the clear and finished versions from the same camera so they line up exactly.
- **Product turn:** hold 1.3 seconds, then a 120 degree turn in 0.6 seconds, slow at both ends. Words leave as it starts and return near its end.
- **Lift apart:** come up out of white, then clear layers move apart over 2.2 seconds, slowing all the way, while the chip warms up between them.
- **Close:** a thin colour edge wipes the end card over the shot in 0.6 seconds.
- **Pacing:** chip shots run 5 to 30 seconds with no cut, product shots 2 to 6 seconds. 30 to 90 seconds in all.

## Sound

Music carries it. The example has no sound effects.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** warm electronic with some orchestra, steady, with one lift. Use `sounds/music.ogg` unless I ask for a new one. Line its lift up with the burst of light.
- **Sound effects:** none by default. If I ask for them, use at most three: the snap, the burst and the product turn.
- **Mix:** about -15 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the name, two or three parts with one or two facts each, what the product does in two or three short stacks, and the closing line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One line per shot: what is on stage, which part is lit, the words, and the change that ends the shot. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each scene and multiply.
4. **Model.** Build my product in Blender from what I sent, in a clear and a finished version. Show me one still of each before going on.
5. **Sheet.** Render one still per shot at full size, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** each scene with the kit (see `kit/README.md`).
7. **Add light and words** with `flat.py` and `shots.py`.
8. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
9. **Join and mix** with `assemble.py`. Line the music's lift up with the burst.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage pale and empty, so the chip is the richest thing in the frame.
- Do let light cause every change: a seam, a sweep, a growing edge.
- Do hold still before each burst. The quiet makes it land.
- Do name one part at a time, and light that part while its words are up.
- Do show the same product twice, clear and then finished, from the same camera.
- Don't fill the sky with extra objects, grids or particles.
- Don't use neon colours for the glow. White in the middle, gold at the edge.
- Don't put more than three facts on screen at once.
- Don't use straight wipes for growing surfaces.
- Don't copy the example's sampler, chip layout, words or name. Copy the look.

## Style values

```yaml
style: Glass Wafer
format: 16:9, 30 fps
colour:
  sky: { top: "#CBDCFB", bottom: "#DDE9FA", bright-patch: "#EEF4FE" }
  ink: "#080B14"
  package: "#23242E"
  chip: ["#0F7C86", "#1BA6B4", "#1F6FC4", "#2B3FA0", "#6A3FB0", "#7FB42E", "#B8963A"]
  light: { core: "#FFFFFF", halo: "#FFBD61" }
  mist: { top: "#8E95A3", bottom: "#E8ECF1" }
type:
  font: Barlow             # free, Google Fonts
  part-name: { weight: 700, size: 54px at 1080p, centred above the chip }
  facts: { weight: 500, size: 36px at 1080p, one or two side by side }
  side-stack: { weight: 700 title + 500 facts, size: 54 / 35px at 1080p, left-aligned }
moves:
  settle: 2.0s ease-out, tilts of 8-11 degrees level out
  threads: { grow: 0.7s, shimmer: 0.6s }
  snap: { close: 0.35s ease-in, flash: 0.3s, cracks: 1.0s }
  spotlight: { outline: 0.3s, sweep: 1.4s, hold: 1.5s }
  frost-grow: { white: 1.0s, dark behind it: 1.2s }
  camera-tilt: 1.9s, from 90 to about 22 degrees above the ground
  burst: { flash: 0.2s, lines: 0.8s, dashes after 1s }
  pull-back: 3.5s
  skin: 1.9s, from the middle outwards
  product-turn: { hold: 1.3s, turn: 0.6s, 120 degrees }
  layers-lift: 2.2s ease-out
  words: { in: 0.3s, out: 0.25s }
pacing: { chip shots: 5-30s with no cut, product shots: 2-6s, total: 30-90s }
sound:
  music: { warm electronic, one lift placed on the burst }
  sfx: none
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: optional
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/glass-wafer/) again and compare: every move in your video matches its clip there.
- The clear and finished products line up exactly while the skin grows.
- Lines of light start at the chip's edge and stay pinned to the product while the camera moves.
- The clear plastic has no grain or flicker. If it has, render the sky inside Blender so the noise filter can clean it.
- Every growing edge branches. None is a straight line.
- Words never overlap the chip or the product.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
