# Tile Chain logo intro and outro

Your logo leads ten thick, glossy tiles round a wide curve. It stops in the middle and the others slide in behind it like a deck of cards. The stack snaps into one tile, waits a moment, then rushes at you until the whole screen is your colour, and the logo lands on it.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands that do one simple thing. The chain promises many. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Says 'all in one place' without a word. The full colour screen is a ready-made cut into your video. |
| **Cons** | The icons need choosing and drawing for your product. Claude does it from a list in the code. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/tile-chain
```

Then watch `styles/tile-chain/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/tile-chain/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has five stages. Do not skip one or merge two.

1. **Ask for my logo.** In one message, ask me for: my logo (an SVG if I have one), my brand name exactly as it should be written, my web address, a tagline if I want one, my brand font if I have one, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920; LinkedIn or Instagram feed: 1080x1350). If I gave you a link, open it, take the logo, colours, font and name from the site, show me what you found and ask if it is right. Do not go on until you have a logo.
2. **Redraw the logo.** Put it into `kit/brand.js` as "Any logo" below describes. Show me your drawing beside my original at the same size. They must match: shape, proportions, colour. How to set up and run the code is in `tools.md` and `kit/README.md`.
3. **Show me the pictures.** Make six stills with my logo, one for each key frame below, on one sheet. Run `python3 film.py still intro 0.3,1.3` and the same with `outro` inside `kit/`, with the times from "Key frames". Say that this costs nothing extra.
4. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
5. **Film it.** Filming the 3D can take over an hour, so tell me how long before you start (see `tools.md`). Make the intro and the outro as two files, with sound. Run `python3 film.py intro`, then `python3 film.py outro` inside `kit/`. The clips land in `kit/out/`. Check them as "Checks" describes, hand me both, and tell me what it cost.

## Recommended tools

| Job | Tool | Free or paid |
|-----|------|--------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scene) | Paid, required |
| Builds and films the 3D scene | Blender, run through Python, starting from `kit/` | Free, required |
| Films the flat logo and the words | Chrome with Playwright | Free, required |
| Joining frames and sound | ffmpeg | Free, required |

No image, video or voice model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** intro and outro videos.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Intro and Outro videos | One logo, the brand name, the web address | Tagline, brand font, brand colours if the logo does not show them |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`. This intro and outro can go on either end of it.

## Any logo

`kit/brand.js` holds the logo in a 64 x 64 box. The code turns it into two pictures, and Blender builds the 3D logo from those.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.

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

- **Tiles.** Thick, glossy, with soft edges and raised icons. All the same size and shape as the logo tile.
- **Colour.** Shades of one colour, plus white. The darkest tiles are close to navy.
- **Depth.** The tail of the chain is nearest to you, so tiles shrink a little as they reach the middle.
- **Light.** One big white light from the upper left. The shine stays on the logo tile until the colour takes over.
- **Colours.** Brand blue `#0B5CFF`: the logo tile and the full screen. Use your colour here. Night blue `#0B1744`: the background behind the chain. Sky blue `#71A0FF`: light tiles and small details. Deep blue `#10307F`: dark tiles. White `#FFFFFF`: white tiles, icons and the words.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. A pale shade of your colour, under the tagline.

## Key frames

1. **The chain** (intro, 0.2 s). Your logo leads ten icon tiles round a wide curve. About six are in the frame at once.
2. **The rush** (intro, 0.75 s). The logo stops and the rest speed up behind it.
3. **The stack** (intro, 0.92 s). The tiles slide in under the logo like cards.
4. **The fill** (intro, 1.75 s). The tile grows until its colour covers the screen.
5. **The other way round** (outro, 0.6 s). In the outro the chain comes from the left, with the tiles in another order.
6. **The end card** (outro, 5.8 s). Logo, name and address in white on a slightly deeper shade of your colour.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The chain** (intro, from 0 s). Start: the tiles are already in the frame, large and close. Path: a wide curve that starts near you and ends in the middle. Gap: about a third of a tile between them.
- **The snap** (intro, from 0.4 s). Stack: the gaps close from 0.40 s to 1.12 s, slow, fast, slow. Flat: the tiles get thinner as they slide in, so the stack stays tidy. Bounce: at 1.12 s the stack becomes one tile, swells and settles.
- **The fill** (intro, from 1.35 s). Grow: from 1.44 s to 1.88 s, slow at first and very fast at the end. Aim: the camera dives into a clear spot on the tile, so the screen ends up one plain colour. Land: the logo lands on the colour in 0.44 s, a little too big, then right.
- **Logo and name** (outro, from 2.1 s). Move: the logo shrinks and slides left in 0.6 s. Name: it slides out from behind the logo in white. Lines: tagline and address rise into place, 0.25 s apart.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): intro at 0 s, outro at 0 s.
- **Soft thud** (`thud.wav`): intro at 1.1 s, outro at 1.4 s.
- **Dive** (`dive.wav`): intro at 1.12 s, outro at 1.42 s.
- **Pop** (`pop.wav`): intro at 1.92 s.
- **Soft slide** (`slide.wav`): outro at 2.62 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do pick icons that show what your product does. They are the list called I in kit/scene3d.py, drawn from lines, circles and rounded boxes. Delete kit/frames3d after changing it.
- Do mix light and dark tiles, so each one stands out from the next.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use the logos of other companies on the tiles without their permission.
- Don't put words on the tiles. They move too fast to read.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Tile Chain
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the other shades are made from it
  background: "#0B1744"
  light: "#71A0FF"
  dark: "#10307F"
  words: "#FFFFFF"
material: { thick glossy tiles, raised icons, soft shadow behind }
chain: { tiles: 10 plus the logo, gap: 0.36 of a tile }
stack: { closes in: 0.72s, one tile at: 1.12s intro, 1.42s outro }
fill: { length: 0.44s, starts slow, ends very fast }
land: { length: 0.44s, a little too big and back }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.84s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { long sweep, soft thud, dive, pop, soft slide, peaks: -23 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
