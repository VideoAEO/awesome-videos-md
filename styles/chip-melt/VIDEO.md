# Chip Melt logo intro and outro

It starts right down among the chips, out of focus at the edges. A wave of light runs through them and out along the circuit lines while the camera lifts, and the lit chips turn out to be your logo. A glossy drop of colour rolls out over them and goes flat. The board goes dark and the logo shrinks to size.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands that want to feel handmade or gentle. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Looks like real close-up filming. A strong opening for anything about AI or computers. |
| **Cons** | The slowest of the three-dimensional logo styles to make. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/chip-melt
```

Then watch `styles/chip-melt/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/chip-melt/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

- **Board.** Nearly black, with thin lines, silver legs and one thin gold frame. Parts are plain, with no writing on them.
- **Light.** Cool and dim, so the glowing chips do the work.
- **Focus.** Soft at the edges when the camera is low, like a close-up photo of something tiny.
- **Melt.** Wet and shiny for a moment, then completely flat.
- **Colours.** Brand blue `#0B5CFF`: the lit chips, the circuit lines and the tile. Use your colour here. Board black `#05070F`: the board and the end card. Pale blue `#BFD5FF`: the front edge of the light. Gold `#A8803C`: the thin frame round the chips. White `#FFFFFF`: the chips that make the mark, and the words.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. A pale shade of your colour, under the tagline.

## Key frames

1. **Down in the chips** (intro, 0.05 s). A low, close view with soft focus at the edges.
2. **The logo in lights** (intro, 0.8 s). From above, the lit chips spell the logo.
3. **The melt** (intro, 1.2 s). A wet drop of colour rolls out from the middle and covers the chips.
4. **Flat** (intro, 1.5 s). The melted logo is now your real logo, still large.
5. **The sweep** (outro, 0.6 s). In the outro the light starts in a corner.
6. **The end card** (outro, 5.4 s). Logo, name and address on black with a soft glow.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The light** (intro, from 0 s). Start: among the chips, with the first ones already lit. Wave: a bright front runs out from the mark and leaves the chips glowing. Lines: the light keeps going along the circuit lines.
- **The lift** (outro, from 0 s). Camera: from just above the chips to straight overhead, fast then slow. Focus: very soft at first, sharp by the time you see the whole logo. Turn: the view straightens as it rises.
- **The melt** (intro, from 1.0 s). Roll: a shiny drop of colour covers the chips in about 0.35 s. It starts in the middle in the intro, and at the lower left in the outro. Wobble: the mark bends a little under the wet surface, then settles into the exact shape. Dark: the board's lights go out as it finishes.
- **The shrink** (outro, from 1.85 s). Size: from 760 to 200 px in 0.72 s, sliding left on the way. Name: it slides out from behind the logo. Lines: tagline and address rise into place, 0.25 s apart.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): intro at 0 s, outro at 0.1 s.
- **Dive** (`dive.wav`): intro at 0.8 s, outro at 1.2 s.
- **Soft thud** (`thud.wav`): intro at 1.94 s.
- **Soft slide** (`slide.wav`): outro at 2.3 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep the board dark, so only the logo glows.
- Do check that the lit chips read as your logo from above before you render everything.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use a mark with very thin lines. The chips can't show them until the melt.
- Don't put real brand names or part numbers on the board.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Chip Melt
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the paler shades are made from it
  board: "#05070F"
  gold: "#A8803C"
  words: "#FFFFFF"
chips: { grid: 30 x 30, three kinds, silver legs, lit tops }
light: { starts: behind the mark in the intro, bottom left corner in the outro }
camera: { from: low and close, to: straight above, fast then slow }
melt: { starts: 1.02s intro, 1.42s outro, length: 0.46s }
shrink: { from: 760px, to: 330px intro, 200px outro, length: 0.56s and 0.72s }
name: { slides out from behind the logo: 0.86s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { long sweep, dive, soft thud, soft slide, peaks: -22 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
