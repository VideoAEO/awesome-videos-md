# Dot Scatter logo intro and outro

The logo squeezes and breaks into glossy round beads. They fly out in a wide swirl, some so close to you that they blur. Then they rush back, pack together in the shape of the tile and melt into the flat logo. In the outro the beads are already filling the room, and they gather before the name appears.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.5 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Dark brands, or a logo with very fine detail. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | The intro starts with your logo, so people see it twice in under three seconds. Works with any logo shape. |
| **Cons** | Very small details in a logo are lost while it is made of beads, for about a tenth of a second. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/dot-scatter
```

Then watch `styles/dot-scatter/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/dot-scatter/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has five stages. Do not skip one or merge two.

1. **Ask for my logo.** In one message, ask me for: my logo (an SVG if I have one), my brand name exactly as it should be written, my web address, a tagline if I want one, my brand font if I have one, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920; LinkedIn or Instagram feed: 1080x1350). If I gave you a link, open it, take the logo, colours, font and name from the site, show me what you found and ask if it is right. Do not go on until you have a logo.
2. **Redraw the logo.** Put it into `kit/brand.js` as "Any logo" below describes. Show me your drawing beside my original at the same size. They must match: shape, proportions, colour. How to set up and run the code is in `tools.md` and `kit/README.md`.
3. **Show me the pictures.** Make six stills with my logo, one for each key frame below, on one sheet. Run `python3 film.py still intro 0.3,1.3` and the same with `outro` inside `kit/`, with the times from "Key frames". Say that this costs nothing extra.
4. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
5. **Film it.** Make the intro and the outro as two files, with sound. Run `python3 film.py intro`, then `python3 film.py outro` inside `kit/`. The clips land in `kit/out/`. Check them as "Checks" describes, hand me both, and tell me what it cost.

## Recommended tools

| Job | Tool | Free or paid |
|-----|------|--------------|
| The agent | **Claude** (Claude Code) | Paid, required |
| Draws every frame | A web page drawn in headless Chrome with Playwright, starting from `kit/` | Free, required |
| Joining frames and sound | ffmpeg | Free, required |

No image, video or voice model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** intro and outro videos.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Intro and Outro videos | One logo, the brand name, the web address | Tagline, brand font, brand colours if the logo does not show them |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`. This intro and outro can go on either end of it.

## Any logo

`kit/brand.js` holds the logo in a 64 x 64 box. The code fills it with beads by itself.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. The beads of the mark sit in a row along each line. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. For several colours, write `{ d: '...', colour: '#...' }`. The shapes are packed with small beads in their own colour.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`. The kit draws the mark in one colour. If mine has more, give each line or shape its own colour where the code draws the mark. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
- **Long name:** if the logo and the name together are wider than 1650 px (930 px in a 1080 px wide frame), make both smaller by the same amount (the tile size and letter size at the top of `outro()` in the scene file).

## Reference images

| File | What it is |
|---|---|
| `examples/intro.mp4`, `examples/outro.mp4` | Our own example at full quality, with the VideoAEO logo |
| `examples/preview.mp4` | The two joined, for a quick look. The Intro and Outro label in the corner is only for this preview: never put it in my clips |
| `examples/keyframes/` | Six frames, in order |
| `kit/` | The code that made it |

Copy the move, not the logo: the VideoAEO mark, name, tagline and address must not appear in my version.

## Look

- **Background.** A pale, cool grey room, lighter in the middle. No floor and no horizon.
- **Beads.** Perfect spheres with one small highlight at the upper left, a darker lower edge and a faint light from below.
- **Depth.** Beads far from the middle distance are blurred, and the nearest ones are huge and very soft.
- **Shadows.** Each bead has a soft shadow below it. The shadow gets closer and tighter as the bead lands.
- **Colours.** Brand blue `#0B5CFF`: the tile and most beads. Use your colour here. Mid blue `#548DFF`: some of the beads. Pale blue `#9DBEFF`: the lightest beads. Deep blue `#0842C5`: the darkest beads. White `#FFFFFF`: the mark, and the beads that make it. Room grey `#F0F3F8`: the background, a little darker at the edges. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The break** (intro, 0.14 s). The logo has just turned into beads and they are starting to swirl outwards.
2. **The burst** (intro, 0.45 s). The beads swirl outwards. The near ones are big and blurred.
3. **The room** (outro, 0.2 s). Beads everywhere, at different depths, each with a soft shadow on the wall.
4. **The pull** (outro, 1.1 s). They rush back to the middle in one turning swirl.
5. **The pack** (outro, 1.68 s). Every bead is home. The white ones line up to make the mark.
6. **The end card** (outro, 5.3 s). The flat logo, the name, the tagline and the address.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The logo breaks up** (intro, from 0 s). Squeeze: the logo shrinks by a few percent in the first 0.1 s. Break: the flat logo turns into beads in about 0.12 s. Fly out: they swirl outwards for 0.7 s, quick at first and then slowing down.
- **The beads come home** (intro, from 0.75 s). Start: from 0.78 s, a few at a time over 0.3 s. Path: a turning curve, never a straight line. Slow start, very fast middle, soft landing. Depth: far and near beads are blurred. They get sharp as they arrive.
- **Beads melt into the logo** (outro, from 1.3 s). Swell: the beads grow until the gaps between them close, in 0.2 s. Flatten: their shine fades and they all turn the same blue. Settle: the logo goes about 5% too big, then settles.
- **Name, tagline, address** (outro, from 1.9 s). Logo: it moves left and gets smaller in 0.68 s. Name: it slides out from behind the logo. Lines: the tagline rises into place, and the address follows 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0.06 s, outro at 0 s.
- **Dive** (`dive.wav`): intro at 1.12 s, outro at 1.0 s.
- **Soft thud** (`thud.wav`): intro at 1.78 s, outro at 1.68 s.
- **Soft slide** (`slide.wav`): outro at 2.1 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep a few beads very close to the camera and blurred. They give the room its depth.
- Do let the beads of the mark be the last to line up, so the logo reads at the very end.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't move the beads in straight lines. They must curve and turn.
- Don't bring in colours that are not in your logo.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Dot Scatter
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.5s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the other blues are made from it
  beads: ["#0B5CFF", "#548DFF", "#9DBEFF", "#0842C5"]
  room: ["#FBFCFE", "#F0F3F8", "#D9E0EC"]   # middle to edges
  ink: "#2F2A28"
beads: { glossy, many sizes, packed inside the tile, white ones on the mark }
burst: { starts: 0.1s, spreads: 0.7s, path: swirl }
gather: { each bead: 0.82s in the intro, 0.95s in the outro, staggered by 0.3s }
depth: { near and far beads blurred, sharp in the middle }
melt: { 0.2s, overshoot: 5% }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { air, dive, soft thud, soft slide, peaks: -23 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
