# Iris Spin logo intro and outro

Rings of big rounded panels spin towards the middle, each ring closing over the last, like the blades of a camera lens. They shut on the brand colour. In the intro they open again on the logo. In the outro the panels fold together and become the logo.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.5 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Viewers who are sensitive to spinning, or a very calm brand film. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Fills the screen from the first frame and looks rich with only one brand colour. The panels take the shape of your own logo. |
| **Cons** | It spins a lot in the first second. A logo with no tile needs one added. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/iris-spin
```

Then watch `styles/iris-spin/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/iris-spin/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The rest of the code reads it from there, and `kit/common.js` makes every other colour from the tile colour.

- **Logo made of lines:** put each line in `lines` as a list of points and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Tile shape:** set `corner`. 16 is a rounded square, 32 is a circle.
- **Black, white or grey tile:** put one of your brand colours in `accent`. The moving parts are mixed from that and the logo stays as it is.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`, and also `ink` (the words) and `link` (the web address, a darker shade of my colour). The kit draws the mark in one colour. If mine has more, give each line or shape its own colour where the code draws the mark. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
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

- **Background.** Warm off-white. You see it through the middle at the start and behind the finished logo.
- **Panels.** Huge rounded squares, eight to a ring, each one tucked under the next. Each one fades softly from light to dark, with no outline.
- **Rings.** Light, dark, light, dark, then the brand colour. Smaller rings stay visible inside the bigger ones.
- **No shadows on the panels.** The fades do that job.
- **Colours.** Sky `#85AEFF`: the first ring. Navy `#092173`: the second and fourth rings. Pale `#DDE8FF`: the third ring. Brand blue `#0B5CFF`: the last ring and the logo tile. Use your colour here. Paper `#FAF8F7`: the background. Ink `#2F2A28`: the name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The first ring** (intro, 0.05 s). Eight light blue panels are already closing in on the first frame.
2. **Rings inside rings** (intro, 0.55 s). Light and dark rings sit inside each other and keep shrinking.
3. **Shut** (intro, 1.02 s). The last ring meets in the middle. The whole screen is the brand colour.
4. **It opens** (intro, 1.3 s). The panels spin away and the logo turns in the opening.
5. **The fold** (outro, 1.4 s). The eight panels slide on top of each other and shrink into one tile.
6. **The name** (outro, 4.8 s). Logo, name, tagline and web address, all still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The rings spin shut** (intro, from 0 s). Rings: five rings of eight panels. A new one starts every 0.24 s. Speed: each ring shrinks to less than half its size every 0.2 s, so it feels like falling in. Edges: the panels in a ring arrive one after another, which makes the edge look like a spiral.
- **It opens on the logo** (intro, from 0.95 s). Shut: the screen is one colour for less than a tenth of a second. Open: the panels keep turning and pull back off the screen in 0.6 s. Logo: the logo grows from the middle, turns upright, and settles by 1.97 s.
- **The panels become the logo** (outro, from 0.95 s). Shape: every panel is the logo tile's own shape, made huge. Fold: all eight slide to the middle and line up while they shrink, in 0.72 s. Mark: the white mark grows from the middle and turns with the panels, so it lands straight on the tile.
- **Name, tagline, address** (outro, from 1.9 s). Move: the logo moves left and gets smaller in 0.66 s. Name: the name slides out from behind it in 0.9 s. Lines: the tagline rises into place, and the address follows 0.22 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0 s.
- **Dive** (`dive.wav`): intro at 0.42 s, outro at 0.42 s.
- **Soft slide** (`slide.wav`): intro at 1.05 s, outro at 1.92 s.
- **Soft thud** (`thud.wav`): outro at 1.68 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do make every panel in the shape of the logo tile.
- Do tuck each panel under the next one, all the way round, with no visible start or end.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't put two rings of the same colour next to each other.
- Don't show the screen shut for longer than a blink in the intro.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Iris Spin
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.5s, words: name, tagline, web address }
colour:
  paper: "#FAF8F7"
  brand: "#0B5CFF"          # swap for your brand colour, the rings are mixed from it
  rings: ["#85AEFF", "#092173", "#DDE8FF", "#092173", "#0B5CFF"]
panels: { per ring: 8, shape: the logo tile, edge: a soft fade from light to dark, no outline }
close: { new ring every: 0.24s, all shut by: 1.0s, turn: about a quarter turn }
open: { intro only: 0.6s, logo grows and turns upright: 0.95s }
fold: { outro only: 0.72s, eight panels line up into one tile }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.9s, size: 176px }
sound: { air, dive, soft slide, soft thud, peaks: -22 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
