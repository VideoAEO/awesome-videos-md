# Engraved Metal logo intro and outro

The camera is right on top of a dark steel plate with the logo cut into it. A strip of light slides across and the grooves flash. The camera lifts away, the light passes once more, and behind it the steel turns into the brand colour until the plate is the flat logo. In the outro the plate hangs tilted in the dark, spins once and lands as the logo.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Playful or very colourful brands, and pages with a white background. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Looks like an expensive product film. Real depth, real reflections. |
| **Cons** | The slowest of the logo styles to film, because every frame is real 3D. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/engraved-metal
```

Then watch `styles/engraved-metal/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/engraved-metal/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has five stages. Do not skip one or merge two.

1. **Ask for my logo.** In one message, ask me for: my logo (an SVG if I have one), my brand name exactly as it should be written, my web address, a tagline if I want one, my brand font if I have one, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920; LinkedIn or Instagram feed: 1080x1350). If I gave you a link, open it, take the logo, colours, font and name from the site, show me what you found and ask if it is right. Do not go on until you have a logo.
2. **Redraw the logo.** Put it into `kit/brand.js` as "Any logo" below describes. Show me your drawing beside my original at the same size. They must match: shape, proportions, colour. How to set up and run the code is in `tools.md` and `kit/README.md`.
3. **Show me the pictures.** Make six stills with my logo, one for each key frame below, on one sheet. The metal comes first, small and quick. Inside `kit/`, run `SC=40 SPP=16 python plate.py intro 24,72,108`, then `SC=40 SPP=16 python plate.py outro 24`. Then run `python3 film.py still intro 0.4,1.2,1.8,2.6` and `python3 film.py still outro 0.4,5`. Say that this costs nothing extra.
4. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
5. **Film it.** Filming the 3D can take over an hour, so tell me how long before you start (see `tools.md`). Make the intro and the outro as two files, with sound. Delete the folder `kit/plate/` first, because frames that are already there are skipped. Inside `kit/`, run `python plate.py intro` and `python plate.py outro` in full, then `python3 film.py intro` and `python3 film.py outro`. The clips land in `kit/out/`. Check them as "Checks" describes, hand me both, and tell me what it cost.

## Recommended tools

| Job | Tool | Free or paid |
|-----|------|--------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scene) | Paid, required |
| Builds and films the 3D scene | Blender, run through Python, starting from `kit/` | Free, required |
| Adds the background, the flat logo and the words | Chrome with Playwright | Free, required |
| Joining frames and sound | ffmpeg | Free, required |

No image, video or voice model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** intro and outro videos.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Intro and Outro videos | One logo, the brand name, the web address | Tagline, brand font, brand colours if the logo does not show them |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`. This intro and outro can go on either end of it.

## Any logo

`kit/brand.js` holds the logo in a 64 x 64 box. `kit/shapes.py` turns it into the plate and the engraving for Blender, and the page draws the flat one from the same numbers, so they line up.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Very thin lines:** under about 2 units in the box the groove nearly closes. Make the line a little thicker for the metal and tell me.
- **Black or very dark tile:** pick a lighter brand colour for the tile, or the last step has nothing to show.
- Run `python shapes.py` inside `kit/` first, with the Python that has bpy. It says if the shapes are clean.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`. If the mark has several colours, make `mark` a list, one colour per line or shape. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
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

- **Background.** Nearly black with a hint of the brand colour. A faint grey glow above while the lamp is on, a glow in the brand colour once the logo is there.
- **Metal.** Dark brushed steel with fine sideways lines, a thick edge and a small polished bevel on every cut.
- **Light.** One long soft strip that slides across, plus two weak blue lamps that only catch the edges.
- **Focus.** Up close only the part you look at is sharp.
- **Colours.** Brand blue `#0B5CFF`: the finished logo tile. Use your colour here. Night `#010610`: the background, a very dark shade of your colour. Dark steel `#23262D`: the plate in shadow. Lit steel `#B9BECB`: the plate under the light. White `#FFFFFF`: the brightest part of the light, the mark and the words.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. White.

## Key frames

1. **Light in the grooves** (intro, 0.4 s). Very close. The light fills the engraving and the brushed lines show.
2. **Lifting away** (intro, 1.2 s). The camera rises and turns to face the plate.
3. **The colour arrives** (intro, 1.8 s). Behind the second pass of light the steel becomes the brand colour.
4. **The logo** (intro, 2.6 s). Flat, clean, exactly as in the brand files.
5. **The whole plate** (outro, 0.4 s). In the outro the plate hangs tilted in the dark.
6. **The end card** (outro, 5.0 s). Logo, name, tagline and address, held still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The light sweeps** (intro, from 0 s). Light: one long, soft strip slides across in about a second. Metal: fine brushed lines stretch the light sideways. The floor of the engraving is smoother and lights up later. Camera: it glides slowly over the engraving, so the edges keep changing.
- **Lift away and colour** (intro, from 0.7 s). Camera: from right above the metal to straight in front, 0.72 to 1.8 s. Colour: a soft edge crosses the plate in 0.6 s, and the steel behind it turns blue. Flat: the metal fades into the flat logo in 0.15 s, at exactly the same size.
- **One spin** (outro, from 0 s). Light: the strip crosses the tilted plate in just under a second, then fades and leaves it nearly black. Spin: one full turn in 0.94 s. You see the plain back for a moment. Land: it faces you as the colour crosses it.
- **The light finds the name** (outro, from 2.0 s). Move: the logo shrinks and moves left in 0.6 s. Name: it slides out in dull grey, and the light runs across it until it is white. Lines: the tagline and the address rise in after it.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): intro at 0.0 s, outro at 0.0 s.
- **Dive** (`dive.wav`): intro at 0.8 s.
- **Soft thud** (`thud.wav`): intro at 1.98 s, outro at 1.92 s.
- **Air** (`air.wav`): outro at 0.9 s.
- **Soft slide** (`slide.wav`): outro at 2.24 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep the plate dark until the light reaches it.
- Do let the colour follow the light, so it looks as if the light paints it.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't light the whole plate evenly. The shadow is half the look.
- Don't add screws, scratches or dust. The metal is new and clean.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Engraved Metal
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the background is made from it
  background: "#010610"
  words: "#FFFFFF"
metal: { colour: dark steel, brushed: sideways, roughness: 0.25, edges: small bevel }
engraving: { depth: 6% of the half width, floor: smoother and lighter }
light: { one strip, 0.5 x 7 plate units, passes: 2 }
intro-camera: { 0.72s to 1.8s, slow start and slow end, lens: 60mm, thin focus up close }
spin: { turns: 1, 0.78s to 1.72s }
colour-change: { 0.6s, soft edge, follows the light }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.86s, size: 176px, then a light pass }
lines: { rise: 0.6s, gap: 0.25s }
sound: { long sweep, dive, soft thud, air, soft slide, peaks: -23 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
