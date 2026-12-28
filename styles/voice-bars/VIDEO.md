# Voice Bars logo intro and outro

The screen is full of voice bars, jumping as if someone is talking. They rush to the middle and pack together into the logo, which keeps jumping for a moment before it settles. In the outro the logo is already talking, moves left, and its bars open out one by one into the letters of the name.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands that have nothing to do with sound, voice or talking. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | The bars tell people what you do before they read a word. It works with any logo shape. |
| **Cons** | A mark with very fine detail is hard to read while it is cut into bars, though it is clear again within a second. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/voice-bars
```

Then watch `styles/voice-bars/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/voice-bars/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The code draws it once, then cuts it into bars.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Mark in several colours:** draw it that way in `fullMark` in `kit/common.js`. The bars show whatever is drawn there.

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

- **Background.** White in the middle, a very pale shade of the brand colour at the edges. No floor and no pattern.
- **Bars.** Thin, upright, round ends, even gaps. Strong colour near the logo and paler further out.
- **The logo as bars.** The same picture cut into eleven upright slices, with gaps between them and rounded ends. The white mark stays readable the whole time.
- **Quiet end.** When the logo has settled nothing else is on screen.
- **Colours.** Brand blue `#0B5CFF`: the logo and the bars nearest to it. Use your colour here. Mid blue `#689AFF`: bars further out. Pale blue `#A7C4FF`: bars at the edges of the screen. Edge `#E9F0FF`: the edges of the background. White `#FFFFFF`: the middle of the background, and the mark. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The voice** (intro, 0.25 s). Bars fill the width of the screen, tall where the voice is loud.
2. **The rush** (intro, 0.9 s). All the bars slide to the middle and pack together.
3. **The logo talks** (intro, 1.27 s). Eleven bars have become the logo. It still jumps, and sends small bars out to both sides.
4. **The logo** (intro, 2.3 s). The gaps have closed. It is your logo, exactly.
5. **Bars to letters** (outro, 1.95 s). Each letter starts as a tall thin bar and opens out, left to right.
6. **The end card** (outro, 4.6 s). Logo, name, tagline and web address, holding still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The voice rushes in** (intro, from 0 s). Start: the bars are already loud on the first frame, up to about 860 px tall. Rush: from 0.42 s they slide to the middle, slow at first and then very fast. Pack: the outer bars shrink to a thin line. The middle eleven grow to the height of the logo.
- **The logo talks, then settles** (intro, from 1.0 s). Slices: the logo is cut into eleven upright bars, and each one stretches on its own. Echo: small bars run out to both sides and fade in about half a second. Close: the gaps shut and the bars level out by 1.7 s.
- **Talking, then moving left** (outro, from 0 s). Burst: bars shoot out from both sides of the logo in the first 0.4 s. Pull back: the left bars are sucked back into the logo. Slide: the logo shrinks from 340 px to 200 px and moves left in 0.6 s. The right bars squeeze into the space for the name.
- **Bars become letters** (outro, from 1.4 s). Front: a front runs left to right in 0.85 s and the bars vanish as it reaches them. Letters: each letter opens from a tall thin bar to its real shape in 0.34 s. Colour: it starts in the brand colour and turns to ink.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0 s.
- **Dive** (`dive.wav`): intro at 0.3 s.
- **Soft thud** (`thud.wav`): intro at 1.1 s.
- **Soft slide** (`slide.wav`): outro at 0.95 s.
- **Pen line** (`draw.wav`): outro at 1.5 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do make the bars move like speech: loud, quiet, loud again.
- Do keep every bar the same width, with round ends.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't let the bars jump at random. Neighbours should rise and fall together.
- Don't add other colours. The bars only use shades of yours.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Voice Bars
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the other shades are made from it
  mid: "#689AFF"
  pale: "#A7C4FF"
  background: ["#FFFFFF", "#F9FBFF", "#E9F0FF"]   # middle to edges
  ink: "#2F2A28"
bars: { width: 18px, step: 34px, ends: round, tallest: 860px }
rush: { starts: 0.42s, length: 0.7s, slow then fast }
logo-bars: { count: 11, gaps close by: 1.76s, stretch: up to 60% }
logo: { intro: 330px, outro: 340px then 200px }
letters: { front: 0.85s, each opens in: 0.34s, colour: brand to ink }
lines: { rise: 0.6s, gap: 0.25s }
sound: { air, dive, soft thud, soft slide, pen line, peaks: -24 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
