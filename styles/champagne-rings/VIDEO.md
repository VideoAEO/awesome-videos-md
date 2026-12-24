# Champagne Rings video style

One metal product, filmed from a few millimetres away. Slow light rolls round its rings, along its edges and over its dial, and most of each frame stays black. The product comes out of the dark, floats small on black, then the lights stutter and it returns in a second colour. The film cuts to white, both finishes glide in and stop, and the name appears at last.

## At a glance

| | |
|---|---|
| **Good for** | Hardware launches and premium product reveals, 20 to 35 seconds, where how it is made is the story. |
| **Not good for** | Software, tutorials, testimonials, or anything that needs explaining. |
| **Best audience** | Buyers, press and fans of well-made things, on a product page, YouTube, a shop screen or an event wall. |
| **Pros** | Looks like an expensive studio shoot with free tools. Needs almost no words, so it works in any language. |
| **Cons** | Slow to render: about an hour and a half for 22 seconds on a computer with no graphics card. Your product needs a good 3D model. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/champagne-rings
```

Then open and look at every image in `styles/champagne-rings/reference/` and pull a few frames from `styles/champagne-rings/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/champagne-rings/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it models the product and writes the lighting, and this style depends on them) | Required |
| Product, light and camera | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Your product in 3D | A STEP, OBJ or GLB file from your design team | A simpler model built from clear photos and the sizes |
| The flash, the words and the join | **Python** with NumPy and Pillow (`kit/finish.py`) | Required, free |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, or record the script yourself |
| Assembly | ffmpeg, the Manrope font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), and one 3D file of the product (STEP, OBJ or GLB) or 8 or more sharp photos covering every side (2000 px wide or more) with its sizes | A second finish or colour, a closing line, the three details you are proudest of |

**General vibe (no 3D file or photos):** not in this style. The film is about one real object, so it needs the real one. Never pass off a made-up object as my product.

**Does not make:** product demo, explainer, thought leadership, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up pocket recorder called "Odrell". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (22 s, 2.35:1, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments halfway through a move | The target for how far the light has travelled mid-shot |
| `kit/` | The code for every shot | Start from this code. Swap the product; keep the lights, the timing and the dark |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our recorder.

## Look

- **Frame.** Wide, 2.35:1, 30 frames a second. If I asked for 16:9, keep the same framing and let the extra height be dark. For 9:16, stand the product upright and follow its long side.
- **Stage.** Warm black `#0B0604` with one soft pool of tan light `#A87E5F` behind the product, off to one side.
- **Metal.** Champagne `#CDB49C` in full light, cream `#FBF0E6` at the hottest point, bronze `#7A5232` where two metal parts reflect each other. Pale and slightly pink, never yellow.
- **Four surfaces on one object.** Matte blasted body, polished edges, turned rings with fine circular grooves, black glass. The contrast between them is what looks expensive.
- **Turned rings** must show bright fans that rotate as the light moves. This needs anisotropic roughness round the ring, not a painted texture, and three narrow lights spaced round it.
- **Light.** Large panels with feathered edges, so every reflection fades out softly. One main light, a weaker rim, almost no fill. Half the frame or more goes to black in the close-ups.
- **Tiny detail.** One or two small details in red `#D8401F`, such as a record light. Nothing else is coloured.
- **Second finish.** One cool colour, ink blue `#3F6490` in ours, with cooler light. It appears once, about two thirds in.
- **Close.** Paper white `#F4F4F4` with no floor and no shadow.

### On-screen type (set in code)

- **Font:** Manrope (free, Google Fonts).
- **No words at all** until the white shot.
- **Name:** SemiBold, about 70 px on a 1920 px wide frame, near-black, beside the product.
- **Line:** Medium, about 26 px, warm grey, one short line.
- **Closing card:** the name at about 96 px, one line of three or four words under it.

## Motion and pacing

- **Dial run:** the light comes up in about 0.4 seconds, then travels round the ring for 2.6 seconds. The camera drifts about 20 degrees.
- **Side slide:** one bar of light passes along the side in about 1.9 seconds. Cut on its last glint.
- **Focus pull:** start fully blurred on a hard cut, sharp in about 1.2 seconds, fast then slow, while the camera turns about 35 degrees and bright fans turn round the ring.
- **Reveal:** 3.6 seconds. A wide light rolls across the top while the glow behind fades from one side.
- **Small on black:** the product sits off-centre on its side and fades up in under a second. A pool of light grows behind it from one side while a highlight crosses the metal and it turns slowly.
- **Colour change:** the light drops twice in 0.27 seconds, light and dark swap places like a photo negative for 0.27 seconds, black for 0.15 seconds, then the second finish fades up over 0.9 seconds. One flash only, for people with photosensitive epilepsy.
- **White close:** hard cut. The product glides in fast and slows to a stop over 3 seconds. The name fades in at 1.3 seconds.
- **Joins:** hard cuts, on a glint or on black.
- **Pacing:** 2 to 2.6 seconds a close-up, 3.6 for the reveal, 3.4 to 7 for the white shot. 20 to 35 seconds in all.

## Sound

Music only. No sound effects.

- **Music:** a deep electronic pulse, dark at first, that opens up as the second finish appears. Use `sounds/music.ogg` unless I ask for a new one, and line its lift up with that moment.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take, ElevenLabs public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, default settings, normal speed, with the music about 14 dB quieter than it.
- **Mix:** about -14 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Shot list.** There is usually no voice, so the script is a shot list: the three or four details to film close, in what order, the second finish, the name and the closing line. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Model.** Import my file or build the product with `kit/model.py` as the pattern. Round every edge: a perfectly sharp edge catches no light and looks fake. Give it the four surfaces.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** Render three frames per shot, early, middle and late, so the light's path can be seen. If a shot looks grey and even, take light away.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Preview the motion.** Render every shot small, every sixth frame, and check that the highlight travels the whole way.
7. **Render** each shot in full (see `kit/README.md`).
8. **Join** with `kit/finish.py`: the flash, the words and the music.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do move the light, not the camera. Each shot needs one highlight that travels.
- Do open so close that people can't tell what the object is.
- Do let most of the frame fall to black in the close-ups.
- Do mix finishes on one object: matte body, polished edges, turned rings, black glass.
- Do save the second colour for one surprise late in the film.
- Do end on white and hold it.
- Don't light the whole product evenly. It looks like plastic.
- Don't put words over the metal.
- Don't use bright yellow gold.
- Don't flash more than once.
- Don't copy the example's recorder, words or name. Copy the look.

## Style values

```yaml
style: Champagne Rings
format: 2.35:1 (1280x544 or 1920x816), 30 fps
colour:
  shadow: "#0B0604"
  glow: "#A87E5F"            # one soft pool behind the product
  metal: "#CDB49C"
  bounce: "#7A5232"
  highlight: "#FBF0E6"
  second-finish: "#3F6490"   # once, late
  close: "#F4F4F4"
  detail: "#D8401F"          # one or two tiny details
type:
  font: Manrope              # free, Google Fonts
  name: { weight: 600, size: 70px on a 1920px wide frame }
  line: { weight: 500, size: 26px on a 1920px wide frame }
  rule: no words until the white shot
light:
  shape: large soft panels with feathered edges
  sweep: 1.9-3.6s, one highlight crosses the metal
  turned-ring: three narrow lights, so it shows bright fans
  fill: almost none
camera: { drift: small and constant, macro depth of field, focus pull: 1.2s fast then slow }
colour-change: { stutter: two short dips in 0.27s, negative flash: 0.27s, black: 0.15s, return: 0.9s }
white: { cut: hard, glide: 3s ease-out, name in: 0.45s at 1.3s }
pacing: { close-ups: 2-2.6s, reveal: 3.6s, white: 3.4-7s, cuts: hard, total: 20-35s }
sound:
  music: dark electronic pulse that opens up on the second finish
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1.5dB }
voice: none
```
