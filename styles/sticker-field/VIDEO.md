# Sticker Field logo intro and outro

The camera starts close to the logo and flies back until it is one small tile among more than a hundred little 3D stickers: cameras, light bulbs, rockets, mugs, plants. A wave runs through them. Then the camera dives back in, the stickers rush past, and the logo is alone. In the outro every sticker is pulled behind the logo, which grows as it takes them.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands that want a strict, quiet look, or that only do one thing. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Shows how much you cover in under two seconds. The 50 stickers are ready to use. |
| **Cons** | New objects have to be built one by one, which takes longer than the rest. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/sticker-field
```

Then watch `styles/sticker-field/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/sticker-field/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **The stickers:** 50 are ready to use in `kit/stickers/`. Ask me which things my brand is about. Build new ones in `kit/tools/objects.py` (each is a short Python function), then swap the names in the two lists at the top of `kit/scene.js`. The 12 in `NEAR` matter most.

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

- **Background.** Nearly white, with a very pale shade of the brand colour at the edges.
- **Stickers.** Small toy-like 3D objects in soft shiny plastic, each with an even white edge as if cut out with scissors, and a soft shadow.
- **Spacing.** An even grid with plenty of air. Each sticker leans and turns a little on its own.
- **Camera.** One smooth move at a time. The field leans back when close and is flat when wide.
- **Colours.** Brand blue `#0B5CFF`: the logo tile. Use your colour here. Pale blue `#DDE8FF`: the edges of the background. Yellow `#FFC629`: bulb, star, pencil and other stickers. Coral `#FF6A4D`: mug and headphones. Green `#2FB573`: cactus, notebook, globe. White `#FFFFFF`: the cut edge round every sticker. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **Pulling back** (intro, 0.3 s). The field leans away and the first stickers come in from the edges.
2. **The field** (intro, 1.0 s). The logo is one small tile in the middle. A wave runs out from it.
3. **The dive** (intro, 1.46 s). The camera goes back in and the stickers rush past.
4. **The logo** (intro, 2.4 s). Only the logo is left.
5. **The gather** (outro, 1.5 s). In the outro every sticker is pulled behind the logo.
6. **The end card** (outro, 5.0 s). Logo, name, tagline and address, held still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The pull back** (intro, from 0 s). Zoom: from about four times closer to the full field in 0.8 s. Lean: the field starts tipped back and turned a little, and straightens as you go. Wave: from 0.62 s a small hop runs outwards from the logo.
- **The dive back in** (intro, from 1.15 s). Speed: slow start, then very fast. The stickers are gone in about a third of a second. Blur: 24 moments or more are averaged into each frame here, so the fast part looks smooth. Logo: it comes forward from 116 to 330 px and swells a little as it lands.
- **Everything is pulled in** (outro, from 0.85 s). Order: the nearest stickers go first, the furthest last. Path: each one backs off a touch, then curves in and shrinks. Logo: it grows with every sticker it takes, then gives one small bounce.
- **Making room for the name** (outro, from 1.9 s). Move: the logo shrinks and moves left in 0.6 s. Name: it slides out from behind the logo. Lines: the tagline and the address rise in after it.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0.0 s, outro at 0.05 s.
- **Dive** (`dive.wav`): intro at 1.1 s, outro at 1.05 s.
- **Soft thud** (`thud.wav`): intro at 1.74 s, outro at 1.86 s.
- **Soft slide** (`slide.wav`): outro at 2.2 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do put the 12 objects that say most about you next to the logo. They are seen up close.
- Do give every object the same light, the same soft plastic and the same white edge.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use logos or characters of other companies as stickers.
- Don't let the stickers touch each other. The space between them keeps it calm.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Sticker Field
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the background is made from it
  background: ["#F8FBFF", "#DDE8FF"]   # middle to edges
  ink: "#2F2A28"
stickers: { objects: 50, places: 116, grid: 13 x 9, spacing: 236 x 204px, white-edge: soft, turn: 34 degrees each way }
pull-back: { zoom: 4.1 to 1, time: 0.8s, lean: 36 degrees to 0 }
wave: { starts: 0.62s, one hop: 0.36s }
dive: { starts: 1.26s, time: 0.48s }
gather: { starts: 0.98s, each: 0.42s, nearest first }
logo: { in the field: 116px, intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.87s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { air, dive, soft thud, soft slide, peaks: -23 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
