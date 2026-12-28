# Glow Trace logo intro and outro

A glowing search bar sits in the dark. It shrinks to a dot of light, the dot draws the logo in one go, and the coloured tile lands behind it with a ring of light. In the outro, the search bar comes back and types the web address.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.8 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Light, airy brands, or a video that opens on a white screen. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Works with almost any logo, and one colour changes the whole look. No 3D, so it is quick to make. |
| **Cons** | It is always dark. A very detailed logo has too many lines to draw in under a second. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/glow-trace
```

Then watch `styles/glow-trace/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/glow-trace/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has five stages. Do not skip one or merge two.

1. **Ask for my logo.** In one message, ask me for: my logo (an SVG if I have one), my brand name exactly as it should be written, my web address, my brand font if I have one, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920; LinkedIn or Instagram feed: 1080x1350). If I gave you a link, open it, take the logo, colours, font and name from the site, show me what you found and ask if it is right. Do not go on until you have a logo.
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
| Intro and Outro videos | One logo, the brand name, the web address | Brand font, brand colours if the logo does not show them |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`. This intro and outro can go on either end of it.

## Any logo

`kit/brand.js` holds the logo in a 64 x 64 box. The rest of the code reads it from there.

- **Logo made of lines:** put each line in `lines` as a list of points, longest first, in the order a pen would draw them, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. The light runs round the outline, then the shape fills in.
- **Long web address:** each letter takes 0.055 s to type. For every letter over 12, add 0.055 to `seconds` of the outro in `kit/film.json`, so the finished screen stays up long enough.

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

- **Background.** Near-black with one wide, faint glow in the brand colour behind the logo. A little film grain stops the dark parts from showing bands.
- **Search bar.** A long pill with a dark inside, a thin bright rim and a soft glow. A small magnifier on the left, a blinking cursor, and no text in the intro.
- **The line.** Pure white, round ends, exactly the thickness it has in the finished logo. The glow sits under it, never on top.
- **The dot.** The brightest thing on screen. It leads the line and is gone when the line is done.
- **Colours.** Night `#060912`: the background. Brand blue `#0B5CFF`: the tile and every glow. Use your colour here. Bar blue `#0D1531`: inside the search bar. Pale blue `#7FB0FF`: the bright part of the bar's rim. Light `#FFFFFF`: the mark, the dot and the words.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Web address:** Hanken Grotesk, weight 600, 44 px. White, typed letter by letter inside the search bar.

## Key frames

1. **The search bar** (intro, 0.56 s). Empty, with a blinking cursor. A light runs round its rim.
2. **The dot** (intro, 1.05 s). The bar has closed. All that is left is one bright dot, ready to draw.
3. **The light draws** (intro, 1.32 s). The dot runs along the logo and leaves a glowing line behind it.
4. **The tile lands** (intro, 1.95 s). The coloured tile pops in behind the mark and sends out one ring of light.
5. **The name** (outro, 2.3 s). The logo moves left and the name slides out from behind it.
6. **The address** (outro, 5.2 s). The search bar is back, with your web address typed inside it.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The bar becomes a dot** (intro, from 0 s). Open: the bar is already growing on the first frame and reaches full width in 0.34 s, going a little too far and coming back. Close: at 0.62 s it shrinks to a dot in 0.3 s. The sides close first, then the height. Drop: the dot falls to where the drawing starts, speeding up on the way.
- **The dot draws the logo** (intro, from 0.9 s). Outline: one stroke round the outside in 0.62 s, slow at both ends and fast in the middle. Inside: the smaller lines start before the outline is done, so it never stops. Glow: two blurs under the white line, one tight and one wide.
- **The tile lands** (intro, from 1.7 s). Pop: the tile grows from nothing in 0.45 s, goes a little too big, then settles. Shrink: at the same time the drawing shrinks from 620 px to 330 px to sit inside it. Ring: one ring in the tile's shape spreads out and fades in 0.65 s.
- **Name, then address** (outro, from 1.8 s). Name: the logo moves left in 0.65 s and the name slides out from behind it. Bar: the search bar opens under the name from a dot in 0.45 s. Typing: one letter every 0.055 s, then the cursor keeps blinking.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): intro at 0.6 s, outro at 0.28 s, outro at 1.98 s.
- **Pen line** (`draw.wav`): intro at 0.98 s, outro at 0.66 s.
- **Soft thud** (`thud.wav`): intro at 1.8 s, outro at 1.48 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do draw the biggest line of the logo first, in one stroke.
- Do keep everything around the light very dark.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use a second glow colour.
- Don't fill the empty search bar with a made-up question.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Glow Trace
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.8s, words: name, web address }
colour:
  night: "#060912"
  brand: "#0B5CFF"          # swap for your brand colour, every glow is made from it
  bar: "#0D1531"
  light: "#FFFFFF"
bar: { size: 820x124, rim: 5px, light runs round the rim, opens: 0.34s }
close: { sides then height: 0.3s, to: 26px dot, then drops to the start of the line }
draw: { outline: 0.62s, slow-fast-slow, inner lines: overlap by 0.12s, total: 0.9s }
glow: { blur: 13px and 38px, colour: brand }
tile: { pop: 0.45s, overshoot: small, ring: 0.65s }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.93s, size: 176px }
address: { typed: 0.055s a letter, inside the bar }
sound: { soft slide, pen line, soft thud, peaks: -24 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
