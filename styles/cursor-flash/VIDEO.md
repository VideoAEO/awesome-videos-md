# Cursor Flash logo intro and outro

A chunky 3D pointer glows in the dark. It tumbles across the screen, and its light picks out a faint outline of the logo as it passes. Then it flies straight at the camera, the screen goes white, and the big field of brand colour behind it turns out to be the inside of the logo. The logo spins down to size on a clean white background.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands with nothing on a screen, or viewers who should not see a bright flash. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Easy to read in a second: click, then logo. Works with any logo and ends on white. |
| **Cons** | It has one full white flash. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/cursor-flash
```

Then watch `styles/cursor-flash/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/cursor-flash/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The rest of the code reads it from there.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Holes in a shape:** keep the hole in the same path as its outline, drawn the other way round.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`, and also `ink` (the words) and `link` (the web address, a darker shade of my colour). If the mark has several colours, make `mark` a list, one colour per line or shape. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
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

- **Background.** Near-black with a soft glow that follows the pointer. After the flash, near-white with two pale tints of the brand colour in the corners.
- **Pointer.** A classic arrow pointer with round corners and real thickness. White face, brand colour on the sides and back, glow all round.
- **Logo hint.** A very faint raised outline of the mark in the dark, visible only near the pointer.
- **The big colour.** Slow-moving patches of lighter and darker brand colour. The same picture fills the screen before the flash and the tile after it.
- **Colours.** Night `#070A16`: the first background. Brand blue `#0B5CFF`: the glow, the full-screen colour and the tile. Use your colour here. Deep blue `#0838A0`: the shadow side of the pointer and the dark corners. Paper `#FBFCFF`: the second background. Ink `#2F2A28`: the name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The pointer roams** (intro, 0.3 s). A thick, glowing pointer. Its light shows a faint outline of the logo in the dark.
2. **It turns to face you** (intro, 1.1 s). The pointer grows and the brand colour starts to fill the dark.
3. **It flies at the camera** (intro, 1.3 s). The white face of the pointer takes over the screen.
4. **Inside the logo** (intro, 1.52 s). The colour that filled the screen is now the tile, still huge and turning.
5. **The name** (outro, 2.46 s). The tile moves left and the name slides out from behind it.
6. **The end frame** (outro, 5.2 s). Logo, name, tagline and address on near-white.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The pointer roams** (intro, from 0 s). Path: one smooth curve from the top right, down and across to the left in 1.1 s. Tumble: it makes one full turn on the way, so you see its thick side and its back. Light: a wide glow follows 0.09 s behind and shows the logo outline only where it falls.
- **It flies at you** (intro, from 0.9 s). Colour: from 0.92 s the brand colour fills the whole background. Dive: the pointer gets about five times bigger in the last 0.14 s. Flash: one flash to white, at 1.4 s.
- **The screen becomes the logo** (intro, from 1.36 s). Shrink: the tile starts at about seven times its final size and drops to 330 px in 0.8 s, very fast at first. Turn: it turns 135 degrees on the way down and lands straight. Colour: the moving light inside the tile fades to your flat brand colour in 0.5 s.
- **The name slides out** (outro, from 1.9 s). Tile: it moves left in 0.68 s. Name: it comes out from behind the tile. Lines: the tagline rises first, the address 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0 s.
- **Dive** (`dive.wav`): intro at 0.98 s, outro at 1.13 s.
- **Soft thud** (`thud.wav`): intro at 1.4 s, outro at 1.55 s.
- **Soft slide** (`slide.wav`): outro at 2.16 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do make the full-screen colour and the tile the same colour, so the join is invisible.
- Do keep the pointer thick, with a bright face and darker sides.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't flash more than once.
- Don't use a flat pointer. The turn only works in 3D.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Cursor Flash
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.6s, words: name, tagline, web address }
colour:
  night: "#070A16"
  brand: "#0B5CFF"          # swap for your brand colour
  paper: "#FBFCFF"
pointer: { thick: yes, face: white, sides: brand colour, glow: brand colour, one full turn }
logo hint: { size: 860px, seen only under the light }
dive: { colour fills: 0.44s, pointer grows 5x: 0.14s, flash: one, white }
shrink: { from: 7x, to: 330px, time: 0.8s, turn: 135deg, fast then slow }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.96s, size: 176px }
sound: { air, dive, soft thud, soft slide, peaks: -23 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
