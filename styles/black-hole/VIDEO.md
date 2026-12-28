# Black Hole logo intro and outro

A black hole hangs in space with a glowing disc around it, seen from the side. The view tips up until you look straight down into it, and the logo appears in the black centre. The disc fades, a bright ring is left, and the ring rushes past the camera. What remains is your logo, alone in the dark, as its colour comes on.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.7 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Friendly, homely or playful brands. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | The most dramatic of the logo moves, and it comes entirely from code. |
| **Cons** | It takes longest to film of the simple styles. It can feel too grand for a small tip video. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/black-hole
```

Then watch `styles/black-hole/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/black-hole/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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
- **A mark that only works in dark colours:** it is still shown in white inside the hole. Its real colours come on with the tile.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`. If the mark has several colours, make `mark` a list, one colour per line or shape. If the tile is a gradient, draw that gradient where the code fills the tile. The finished frame must match my logo exactly.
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

- **Background.** Black space with small stars. They turn into curved streaks as the view turns.
- **The disc.** Thin and streaky, turning all the time. White-hot near the middle, deep brand colour at the edge. The light bends over the top of the hole, as it would in a real one.
- **The ring.** One clean bright circle round a pure black middle.
- **The logo.** White mark first, then a dark tile with a thin lit edge, then full colour.
- **Colours.** Space `#02030A`: the background and the middle of the hole. Brand blue `#0B5CFF`: the disc and the finished tile. Use your colour here. Pale blue `#71A0FF`: the hot inner part of the disc and the stars. White `#FFFFFF`: the bright ring, the mark and the name.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. A pale tint of the brand colour, under the tagline.

## Key frames

1. **From the side** (intro, 0.1 s). A glowing disc around a black centre. The light bends over the top.
2. **It tips up** (intro, 0.6 s). The view rises and the logo comes into focus in the middle.
3. **Looking in** (intro, 1.0 s). Straight down into it. Stars stretch into circles.
4. **The ring** (intro, 1.45 s). The disc has faded. One bright ring is left, getting bigger.
5. **The colour comes on** (intro, 1.7 s). The ring has gone past and the tile lights up.
6. **The end frame** (outro, 5.3 s). Logo, name, tagline and address on black.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The view tips up** (intro, from 0 s). Start: side on, almost level with the disc. Rise: from 0.12 s the view swings up to straight overhead, by 1.3 s. Logo: the white mark comes into focus in the black centre from 0.3 s to 0.74 s.
- **The ring rushes past** (intro, from 1.0 s). Fade: the disc fades and leaves one bright ring. Rush: the ring speeds up and is off the screen by 1.6 s. Edge: a thin line of light runs round the edge of the dark tile.
- **The logo lights up** (intro, from 1.5 s). Colour: the tile goes from black to your brand colour in 0.4 s. Swell: it grows by about 8% and settles back. Glow: a soft glow in the brand colour stays behind it.
- **The name slides out** (outro, from 2.1 s). Tile: it moves left in 0.68 s. Name: it comes out from behind the tile. Lines: the tagline rises first, the address 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0.1 s.
- **Dive** (`dive.wav`): intro at 1.28 s, outro at 1.51 s.
- **Soft thud** (`thud.wav`): intro at 1.68 s, outro at 1.91 s.
- **Soft slide** (`slide.wav`): outro at 2.29 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep the middle of the hole pure black, so the logo has a clean place to sit.
- Do let the ring speed up as it leaves. A steady speed looks like a zoom.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use orange and purple space colours. Stay with the brand colour.
- Don't put the logo on top of the bright disc.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Black Hole
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.7s, words: name, tagline, web address }
colour:
  space: "#02030A"
  brand: "#0B5CFF"          # swap for your brand colour, the disc is made from it
hole: { light bends round it, disc: thin, streaky, brighter on one side }
view: { from: nearly level, to: straight overhead, time: 1.2s, slow-fast-slow }
stars: { short curved streaks, longest while the view is turning }
ring: { rushes past: 0.6s, speeds up all the way }
tile: { dark with a lit edge, then brand colour: 0.4s, swell: 8% }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.96s, size: 176px }
sound: { air, dive, soft thud, soft slide, peaks: -22 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
