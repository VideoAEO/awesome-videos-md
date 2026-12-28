# Dot Matrix logo intro and outro

A dark wall of more than five thousand round dots, like an old station board. Waves of colour ripple through it as the dots flip over. Then the dots spell the logo from top to bottom, flickering into place, swell until they touch, and become the finished logo. In the outro, small dots spell the name the same way.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.3 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Soft, natural or hand-made brands. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | It fills the whole screen from the first frame and works with any logo and any colour. |
| **Cons** | It is always dark. Fine detail only shows once the dots have joined up. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/dot-matrix
```

Then watch `styles/dot-matrix/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/dot-matrix/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The code draws it once, then reads which dots to light.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Too coarse to read?** In `kit/scene.js`, make `D` smaller and `COL`, `ROW` and `TN` larger by the same amount.
- **The waves** in the intro are triangles because our logo is one. The shape is one line, `tri`, in `kit/scene.js`. Change it to suit my logo: for circles use `Math.hypot(x, y)`, for squares `Math.max(Math.abs(x), Math.abs(y))`.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`, and also `ink` (the words) and `link` (the web address, a darker shade of my colour). The kit draws the mark in one colour. If mine has more, give each line or shape its own colour where the code draws the mark. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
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

- **Board.** Near-black, with every dot faintly visible even when it is off.
- **Dots.** Flat round discs in a strict grid. When one turns over it narrows to a thin line, then opens again in its new colour.
- **Waves.** Wide bands with soft edges, white along the middle and the brand colour on both sides.
- **Finish.** No dots are left at the end. The logo and words are perfectly sharp, with one soft glow behind the logo.
- **Colours.** Board `#0A0C12`: the background. Dot, off `#1A1E29`: the dark side of every dot. Brand blue `#0B5CFF`: most of the lit dots, and the tile. Use your colour here. Mid blue `#689AFF`: dots inside the waves. Pale blue `#A7C4FF`: waves near the edges, and the web address. White `#FFFFFF`: the top of each wave, the mark and the words.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. Pale brand blue, under the tagline.

## Key frames

1. **The ripple** (intro, 0.3 s). Triangles of light grow out from the middle, a shape taken from our logo.
2. **Spelling it out** (intro, 1.05 s). Dots switch over from the top down. Some flicker before they stay on.
3. **The logo in dots** (intro, 1.45 s). The whole logo, 32 dots wide.
4. **The logo** (intro, 2.5 s). The dots have joined and it has shrunk to size, with a soft glow behind.
5. **The name** (outro, 2.15 s). Smaller dots spell the name, row by row.
6. **The end card** (outro, 4.9 s). Sharp white words beside the logo.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The ripple** (intro, from 0 s). Dots: they sit 20 px apart, and each one is a disc that turns over, so it goes thin and then wide again. Waves: triangles grow out from the middle, a new one about every half second. Colour: brand colour at the sides of a wave, white along the top.
- **Spelling the logo** (intro, from 0.6 s). Order: from 0.62 s the dots switch from top to bottom, a little out of step with each other. Flicker: about a third of them blink off once more before they stay on. Clear: the rest of the wall goes dark from the middle outwards.
- **The dots join up** (intro, from 1.4 s). Swell: the dots grow until they touch, in 0.34 s. Swap: the real logo comes up behind them, so there is no jump. Shrink: it goes from 640 px to 330 px and a soft glow appears.
- **Logo left, name in dots** (outro, from 1.4 s). Move: the logo shrinks and moves left in 0.67 s. Dots: the name is spelled in dots 6 px apart, with a few stray sparks. Sharp: the dots swell and become clean letters in 0.3 s.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0 s.
- **Pen line** (`draw.wav`): intro at 0.62 s, outro at 0.58 s, outro at 1.78 s.
- **Soft thud** (`thud.wav`): intro at 1.52 s, outro at 1.42 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do shape the waves like something in your logo.
- Do keep the dots in one fixed grid. Only their colour and turn change.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't let the dots drift or bounce.
- Don't make the grid so coarse that people cannot read the logo.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Dot Matrix
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.3s, words: name, tagline, web address }
colour:
  board: "#0A0C12"
  dot-off: "#1A1E29"
  brand: "#0B5CFF"          # swap for your brand colour, the lighter shades are made from it
  words: "#FFFFFF"
grid: { dots: 96x54, step: 20px, dot: 16px, logo: 32 dots wide }
flip: { a disc turning over: 0.11s, flicker: one dot in three }
spell: { starts: 0.62s, top to bottom: 0.5s }
join: { dots swell: 0.34s, then the logo shrinks in 0.56s }
logo: { intro: 640px then 330px, outro: 640px then 200px }
name: { dots: 6px apart, spelled: 0.6s, sharp in: 0.3s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { air, pen line, soft thud, peaks: -25 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
