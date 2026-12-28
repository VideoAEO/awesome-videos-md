# Pixel Stretch logo intro and outro

Eight long blocks shoot across a warm, pale screen. Their back ends catch up and they snap together into one chunky tile. The mark grows on it pixel by pixel, then the pixels get finer in three quick steps until the logo is sharp. In the outro the blocks come from above and below, and more blocks stretch out to uncover the name and the address.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.4 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands with a soft, natural or luxury look. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Quick, bold and easy to recognise. It makes itself from any logo, with nothing to draw. |
| **Cons** | Very thin or detailed logos lose their shape in the pixel stage. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pixel-stretch
```

Then watch `styles/pixel-stretch/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pixel-stretch/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The code draws it once, reads it as 8, 16, 32 and 64 pixels across, and builds the blocks from that.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Thin details:** they can vanish at 16 pixels. If the pixel version is hard to recognise, change `CELLS` at the top of `kit/scene.js` from 16 to 20 or 24.
- **Background:** `BG` at the top of `kit/scene.js`.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`, and also `ink` (the words) and `link` (the web address, a darker shade of my colour). If the mark has several colours, make `mark` a list, one colour per line or shape. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
- **Long name:** the logo and the name shrink together by themselves so they never run past 1650 px. In a 1080 px wide frame, change that limit in the kit to 930 px. Look at the still and check it is easy to read.

## Reference images

| File | What it is |
|---|---|
| `examples/intro.mp4`, `examples/outro.mp4` | Our own example at full quality, with the VideoAEO logo |
| `examples/preview.mp4` | The two joined, for a quick look. The Intro and Outro label in the corner is only for this preview: never put it in my clips |
| `examples/keyframes/` | Six frames, in order |
| `kit/` | The code that made it |

Copy the move, not the logo: the VideoAEO mark, name, tagline and address must not appear in my version.

## Look

- **Background.** One flat warm off-white. No gradient, no shadow until the logo is finished.
- **Blocks.** Flat colour, soft corners, no outline. Blocks of the same shade melt together where they touch.
- **Pixels.** Big and chunky, with small soft bridges at the corners.
- **Finish.** The final logo is sharp and gets a very soft shadow.
- **Colours.** Brand blue `#0B5CFF`: the logo tile and two of the blocks. Use your colour here. Deep blue `#0843BA`: one block. Mid blue `#5C92FF`: two blocks, and the one that uncovers the address. Soft blue `#96B9FF`: two blocks, and the one that uncovers the tagline. Pale blue `#C0D4FF`: one block. Warm white `#F7F2EC`: the background. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The stretch** (intro, 0.25 s). Long blocks reach in from both sides, each a different shade.
2. **The snap** (intro, 0.72 s). The back ends catch up and the blocks close into one stack.
3. **The pixel logo** (intro, 1.3 s). A chunky version of the mark, 16 pixels wide, with soft corners.
4. **The logo** (intro, 2.3 s). The pixels got finer in three steps, and now it is your real file.
5. **From above and below** (outro, 0.3 s). In the outro the blocks are upright and slide in like piano keys.
6. **The end card** (outro, 5.0 s). Logo, name, tagline and address, held still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **Stretch and snap** (intro, from 0 s). Front: each block shoots in with its front end first, 0.035 s after the last. Back: the back end follows about a third of a second later. That gap is the stretch. Snap: the rows close up and overshoot a little, and each block turns your brand colour as it lands.
- **The mark grows** (intro, from 0.86 s). Order: from the bottom row up, in 0.38 s. Pixels: each one springs up a little too tall, then settles. Joins: pixels that touch melt together, so the corners look soft.
- **From pixels to logo** (intro, from 1.38 s). Steps: 16 pixels wide, then 32, then 64, then the real logo, all in 0.27 s. Kick: every step gives a tiny jump in size. Size: the logo shrinks from 680 to 330 px, a little slower than the steps.
- **Blocks uncover the words** (outro, from 1.75 s). Move: the logo slides left in 0.56 s. Name: a block stretches out to the full width, then its back end follows and leaves the name. Lines: paler blocks do the same for the tagline and the address.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0.05 s, outro at 0.05 s.
- **Soft thud** (`thud.wav`): intro at 0.78 s, outro at 0.78 s.
- **Soft slide** (`slide.wav`): intro at 1.36 s, outro at 1.98 s, outro at 2.6 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep all blocks in shades of one brand colour.
- Do let the front of each block arrive well before its back. That is the whole feel.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use sharp square corners. Pixels that touch should melt together a little.
- Don't let the finished pixel logo sit still instead of sharpening it right away.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Pixel Stretch
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.4s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the shades are made from it
  background: "#F7F2EC"
  ink: "#2F2A28"
blocks: { count: 8, gap: 0.035s, front: 0.68s fast start, back: 0.54s slow start }
snap: { at: 0.86s, overshoot: small }
pixels: { grid: 16 x 16, grow: 0.38s, corners: soft }
finer: { steps: 16 to 32 to 64 to logo, time: 0.27s, size-kick: 4% }
logo: { while building: 680px, intro: 330px, outro: 200px }
name: { uncovered by a block: 0.66s, size: 176px }
lines: { uncovered by a block: 0.66s, gap: 0.28s }
sound: { air, soft thud, soft slide, peaks: -25 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
