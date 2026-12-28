# Petal Bloom logo intro and outro

Rings of tiny seeds glow in the dark around a small tile. They open from the middle outwards into a big flower, light in the centre and deeper at the edges. The flower turns slowly, then the petals fold in behind the tile as it grows, and the mark grows out of small white seeds of its own.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.8 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Hard, technical or very serious brands. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Fills the whole screen, so it catches the eye even in a small player. One colour changes everything. |
| **Cons** | It is always dark, and a brand colour that is nearly white or nearly black needs a second colour for the petals. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/petal-bloom
```

Then watch `styles/petal-bloom/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/petal-bloom/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The flower, the seeds and the background all take their colour from `tile`.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. A white seed is placed about every 12 units along each line. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. For several colours, write `{ d: '...', colour: '#...' }`. The shape fills in from about 22 seeds spread inside it.
- **Very pale or very dark brand colour:** the petals need room to go lighter and darker. Use a second brand colour for the flower and tell me which one.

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

- **Background.** A very dark shade of the brand colour, with one wide, faint glow behind the logo.
- **Petals.** Smooth, slightly pointed shapes with a fold down the middle. One half catches the light and the other half is in shade.
- **Layers.** Six rings, each on top of the one outside it, with a soft shadow under every petal.
- **The tile.** Always the flattest, cleanest thing on screen, right in the heart of the flower.
- **Colours.** Night `#050F2A`: the background, made from your colour. Brand blue `#0B5CFF`: the tile and the outer petals. Use your colour here. Mid blue `#5E93FF`: the petals in the middle rings. Pale blue `#C9DBFF`: the tips of the inner petals. White `#FFFFFF`: the mark, its seeds and the words.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. A pale version of the brand colour, under the tagline.

## Key frames

1. **The seeds** (intro, 0.15 s). Six rings of tiny seeds around a small tile. The mark is still a handful of white dots.
2. **Opening** (intro, 0.58 s). The inner petals are open and the outer ones are just starting.
3. **Full bloom** (intro, 1.05 s). The flower fills the screen, edge to edge.
4. **Folding in** (intro, 1.42 s). The petals pull back behind the tile while the tile and the mark grow.
5. **The logo** (intro, 2.5 s). Only the logo is left, with a soft glow behind it.
6. **The end card** (outro, 5.6 s). The logo, the name, the tagline and the address in white.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **Seeds open into petals** (intro, from 0 s). Seeds: most of them are there on the first frame, and the last pop in within 0.4 s. Order: from 0.3 s the rings open one after another, 0.055 s apart, from the middle out. Turn: every second ring turns the other way while it opens.
- **The petals fold in** (intro, from 1.0 s). Order: the outer ring goes first and the inner ring last. Time: all the petals are behind the tile in about 0.6 s. Tile: it more than doubles in size at the same time, goes about 5% too big, then settles.
- **The mark grows** (intro, from 1.15 s). Seeds: small white dots sit where the lines will be. Grow: each dot runs out along its line, both ways, with round ends. Join: the pieces meet and become one clean line in 0.7 s.
- **Name, tagline, address** (outro, from 2.1 s). Logo: it moves left and gets smaller in 0.68 s. Name: it slides out from behind the logo. Lines: the tagline rises into place, and the address follows 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0.25 s, outro at 0.25 s.
- **Dive** (`dive.wav`): intro at 1.12 s, outro at 1.35 s.
- **Soft thud** (`thud.wav`): intro at 1.62 s, outro at 1.9 s.
- **Soft slide** (`slide.wav`): outro at 2.3 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do let the flower reach the edges of the screen before it folds in.
- Do keep the inner petals lighter than the outer ones, so the logo stands out in the middle.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use a real photo of a flower.
- Don't give the petals different colours. They are all shades of one.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Petal Bloom
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.8s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, every petal is made from it
  night: "#050F2A"
  petals: ["#C9DBFF", "#5E93FF", "#0B5CFF"]   # middle to edges
  words: "#FFFFFF"
flower: { rings: [8, 13, 13, 21, 21, 34], drawn back to front, soft shadow under each petal }
bloom: { starts: 0.3s, each ring: 0.8s, gap: 0.055s, rings turn opposite ways }
fold-in: { starts: 1.12s in the intro and 1.35s in the outro, outer ring first, 0.6s }
mark: { grows from white seeds: 0.7s, round ends }
tile: { 40% of its size in the flower, then full size, overshoot: 5% }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { air, dive, soft thud, soft slide, peaks: -25 to -22 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
