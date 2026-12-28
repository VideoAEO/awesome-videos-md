# Firefly Orbit logo intro and outro

Your logo is a dark glass tile, almost invisible. Nine points of light fly round it, some in front and some behind, and each one lights the glass as it goes by. They spiral in, meet in one soft burst, and fly out again as the logo switches on: solid white, then only outlines, then full colour. In the outro the lights settle as still stars around the name.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Light, airy brands, or a video that opens on a white screen. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | It looks 3D but needs no 3D program. The lights keep moving, so it never feels empty. |
| **Cons** | It is always dark. Very thin logos catch less light. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/firefly-orbit
```

Then watch `styles/firefly-orbit/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/firefly-orbit/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

- **Background.** Near-black, with one huge out-of-focus ring of light that slides in from the lower left.
- **Glass logo.** The tile and the mark are slightly raised with soft edges. They have almost no light of their own.
- **Lights.** A small white middle, a glow in a tint of the brand colour, and a thin tail. Lights nearer the camera are bigger and softer.
- **Burst.** One soft burst in the brand colour that clears in a few frames.
- **Colours.** Black `#04060D`: the background. Brand blue `#0B5CFF`: the finished tile and the glow. Use your colour here. Lamp blue `#85AEFF`: the light that falls on the glass. Haze `#CEDEFF`: the bright middle of the big soft ring. White `#FFFFFF`: the middle of each light, the mark and the name.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. A pale tint of the brand colour, under the tagline.

## Key frames

1. **The lights circle** (intro, 0.3 s). Nine lights with short tails fly round a dark glass logo.
2. **They close in** (intro, 1.1 s). The rings shrink and the glass gets brighter as the lights come near.
3. **Solid** (intro, 1.5 s). After the burst the mark is solid white and the lights fly out.
4. **Outline** (intro, 1.68 s). For a moment only the edges are drawn.
5. **Colour** (intro, 2.0 s). The tile fills with your brand colour.
6. **The end frame** (outro, 5.2 s). The lights stop as small still stars around the name.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The lights circle** (intro, from 0 s). Paths: nine lights, each on its own tilted ring, some passing behind the logo. Tails: each light leaves a tail 0.3 s long. Glass: the edges and the mark catch the light from whichever point is nearest.
- **They meet** (intro, from 0.7 s). Spiral: from 0.68 s the rings shrink to nothing in about 0.6 s, turning faster and faster. Burst: all the lights meet at 1.3 s in one soft burst. Out: they fly back out in 0.95 s.
- **The logo switches on** (intro, from 1.3 s). Solid: white mark on dark glass for about 0.2 s. Outline: only the edges of the tile and the mark for about 0.2 s. Colour: the brand colour floods in over 0.22 s.
- **Lights around the name** (outro, from 2.0 s). Name: the logo moves left in 0.68 s and the name slides out from behind it. Ring: a wide ring of eleven lights opens around the words and never crosses them. Stop: the ring slows and is still by 4.2 s.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0 s.
- **Dive** (`dive.wav`): intro at 0.88 s, outro at 0.88 s.
- **Soft thud** (`thud.wav`): intro at 1.29 s, outro at 1.29 s.
- **Soft slide** (`slide.wav`): outro at 2.12 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do let some lights pass behind the logo and some in front.
- Do make the glass react to every light. That is what makes it look real.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't let a light cross the words.
- Don't use more than about a dozen lights. It turns into a starfield.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Firefly Orbit
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.6s, words: name, tagline, web address }
colour:
  black: "#04060D"
  brand: "#0B5CFF"          # swap for your brand colour, the lights are tints of it
lights: { count: 9, tails: 0.3s, own tilted ring each, in front of and behind the logo }
glass: { dark tile, raised mark, soft bevels, lit only by the lights }
haze: { one huge blurred ring, slides in from the lower left }
meet: { spiral: 0.6s, burst: one, soft }
switch on: { solid: 0.2s, outline: 0.2s, colour: 0.22s }
end ring: { count: 11, wide and flat, stops before the hold }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.96s, size: 176px }
sound: { air, dive, soft thud, soft slide, peaks: -22 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
