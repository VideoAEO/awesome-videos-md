# Toy Orbit logo intro and outro

Six shiny toy icons circle in soft blue daylight. They speed up, spiral into the middle and vanish, and the logo spins out of the same spot as a thick 3D tile. In the outro the logo comes first and throws the icons out, then pulls them back in before the name appears.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Serious topics, and brands with a flat, strict look. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Shows what you do before the logo lands. Real 3D, but light enough to make on an ordinary computer. |
| **Cons** | The icons need to be built for your brand, which takes longer than the logo itself. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/toy-orbit
```

Then watch `styles/toy-orbit/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/toy-orbit/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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
| Draws the 3D scene | three.js in headless Chrome with Playwright, starting from `kit/` | Free, required |
| Loads the 3D library | Node.js (npm) | Free, required |
| Joining frames and sound | ffmpeg | Free, required |

No image, video or voice model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** intro and outro videos.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Intro and Outro videos | One logo, the brand name, the web address | Tagline, brand font, brand colours if the logo does not show them |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`. This intro and outro can go on either end of it.

## Any logo

`kit/brand.js` holds the logo in a 64 x 64 box. The code builds both the 3D logo and the flat one from it.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. They become rounded tubes. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. They become thick plastic shapes.
- **The icons** are built one by one in `kit/scene.js` (video, search, answer, article, chart, play). Ask me which six things my brand brings together and build those instead.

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

- **Background.** White in the middle, a pale shade of the brand colour at the edges. No floor and no horizon.
- **Toys.** Thick shapes with round edges, shiny plastic, soft white highlights. Nothing thin, nothing sharp.
- **Light.** One big soft light from the upper left, with a soft shadow falling on the wall behind.
- **Depth.** The icons pass nearer and further away as they circle, so they change size a little.
- **Colours.** Brand blue `#0B5CFF`: the logo tile and most icons. Use your colour here. Sky blue `#7FB2FF`: the speech bubble and small details. Deep blue `#0A1F5C`: the magnifier's handle. Pale blue `#BFD5FF`: the edges of the background. White `#FFFFFF`: the middle of the background, the mark and two icons. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The orbit** (intro, 0.35 s). Six toy icons on a wide circle, each turning on its own.
2. **The pull** (intro, 0.85 s). They speed up and spiral in, spinning and shrinking.
3. **The logo spins out** (intro, 1.2 s). The 3D tile comes out of the same spot, with a thin ring spreading behind it.
4. **The logo** (intro, 2.55 s). The 3D logo has turned into your flat logo, in your exact colour.
5. **The burst** (outro, 1.0 s). In the outro the logo is there first and throws the icons out around it.
6. **The end card** (outro, 5.8 s). The 3D logo has turned into your flat one, beside the name.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **Orbit and pull** (intro, from 0 s). Start: the icons are already flying out on the first frame. Circle: a wide, flat circle that also moves nearer and further from you. Pull: from 0.52 s they spiral in, each one 0.035 s after the last.
- **The spin out** (intro, from 1.0 s). Turn: one and a half turns, very fast at first, facing you after about a second. Size: it grows a little too big, then settles. Rings: two thin rings spread out from the middle and fade. Flat: in the last half second the 3D logo fades into your flat one.
- **Out and back in** (outro, from 0 s). Logo: it spins in with one turn in 0.75 s. Out: the icons shoot out from behind it, 0.03 s apart. In: at 1.32 s they rush back in, and the logo swells as it takes them.
- **From 3D to flat** (outro, from 2.0 s). Move: the logo shrinks and moves left in 0.67 s. Name: it slides out from behind the logo. Flat: the 3D logo fades into the flat one in 0.3 s, so the last frame matches your brand files.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): intro at 0 s, outro at 2.45 s.
- **Dive** (`dive.wav`): intro at 0.55 s, outro at 1.3 s.
- **Soft thud** (`thud.wav`): intro at 1.1 s, outro at 1.83 s.
- **Air** (`air.wav`): outro at 0 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do choose icons that show what you do. Six is enough.
- Do give every icon the same shiny plastic and the same soft light.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use the logos of other companies as icons without their permission.
- Don't add more colours. The icons only use shades of yours.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Toy Orbit
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the other shades are made from it
  light: "#7FB2FF"
  dark: "#0A1F5C"
  background: ["#FFFFFF", "#EDF3FF", "#BFD5FF"]   # middle to edges
  ink: "#2F2A28"
material: { shiny plastic, clear coat, soft shadow on the wall behind }
icons: { count: 6, orbit: wide and flat, each turns on its own }
pull: { starts: 0.52s, gap: 0.035s, spins while it shrinks }
logo-spin: { turns: 1.5 in the intro, 1 in the outro, very fast start }
rings: { count: 2, spread: 0.75s and 0.83s }
logo: { outro: 200px, turns flat in 0.3s at the end of both clips }
name: { slides out from behind the logo: 0.88s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { soft slide, dive, soft thud, air, peaks: -24 to -18 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
