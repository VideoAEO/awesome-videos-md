# Button Press logo intro and outro

A white button floats over a wall of soft pale keys. A cursor glides in and presses it. Brand colour floods the button from the exact point of the click, a wave of colour runs out through the keys and clears them away, and the button springs back up as the logo. In our example the play icon on the button turns upright and becomes the logo's own triangle.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.4 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands with nothing to click: food, places, events. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Everyone understands a click. Clean and bright, and quick to make. |
| **Cons** | It looks like software, so it can feel cold for a craft or a person. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/button-press
```

Then watch `styles/button-press/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/button-press/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. The shape then wipes in from the bottom.
- **`triangle`:** if my mark has a triangle in it, put its three corners here and the play icon turns into it. If it has none, set it to `null`.
- **`button`:** the word on the button in the outro. Ask me for one short word, ideally one that my tagline picks up. `''` leaves only the play icon.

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

- **Keys.** A wall of soft square keys, almost white, each with a thin darker edge below so it looks raised. They move up and down slowly before the click.
- **Button.** White, rounded at both ends, with a side wall and a wide soft shadow, so it clearly sits above the keys.
- **Cursor.** Black arrow, white outline, soft shadow, large enough to read on a phone.
- **Shadow.** One soft shadow under the finished logo, in a dark shade of the brand colour.
- **Colours.** Brand blue `#0B5CFF`: the button after the click, and the logo. Use your colour here. Dark side `#0846C2`: the side wall of the button, made from your colour. Wave `#6397FF`: the keys as the wave passes, made from your colour. Key `#F4F7FD`: the top of each key. Gap `#DFE7F6`: between the keys, before the click. Page `#F6F8FD`: the clean page at the end. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The cursor arrives** (intro, 0.03 s). The cursor is already in the picture. The keys under it dip and take on a little colour.
2. **The click** (intro, 0.76 s). The button sinks and the colour floods out from the tip of the cursor.
3. **The wave** (intro, 1.0 s). The button is closing into a square. The wave has reached the third ring of keys.
4. **The triangle** (intro, 1.35 s). The play icon has turned upright. The keys behind the wave have shrunk away.
5. **The word** (outro, 0.6 s). In the outro the button has a word on it. Ours says Unlock, to match the tagline.
6. **The end card** (outro, 5.0 s). Logo, name, tagline and web address, all still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The click** (intro, from 0.35 s). Arrive: the cursor curves in and stops on the button at 0.5 s. Press: the button sinks and gets 5% smaller in 0.07 s, then waits 0.17 s before it lets go. Flood: brand colour spreads from the tip of the cursor and fills the button in about a quarter of a second.
- **The wave** (intro, from 0.66 s). Speed: the ring of colour leaves the button at 1750 pixels a second and is off the screen in about 0.6 s. Keys: each key is pushed down and coloured as the ring passes, then shrinks to nothing. Cursor: it is thrown off to the lower right once the button springs back.
- **Button to logo** (intro, from 0.8 s). Close: the wide button closes into the logo's square in half a second and springs a little past it. Turn: the play icon turns a quarter turn to the left, opens up and becomes the logo's triangle. Draw: the rest of the mark draws itself in 0.38 s, then the button goes flat.
- **Name and lines** (outro, from 1.85 s). Name: the logo moves left in 0.68 s and the name slides out from behind it. Lines: the tagline rises into place at 2.9 s, the web address 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Air** (`air.wav`): intro at 0 s, outro at 0 s.
- **Click** (`click.wav`): intro at 0.6 s, outro at 0.8 s.
- **Soft slide** (`slide.wav`): intro at 0.84 s, outro at 1.04 s, outro at 1.98 s.
- **Soft thud** (`thud.wav`): intro at 1.24 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do start the colour and the wave from the click, so one clearly causes the other.
- Do let the keys near the cursor react before the click.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't let the cursor sit still on the button for more than half a second.
- Don't leave any key on the page once the logo has landed.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Button Press
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.4s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the wave and the side wall are made from it
  keys: "#F4F7FD"
  gaps: "#DFE7F6"
  page: "#F6F8FD"
  ink: "#2F2A28"
keys: { size: 112px, spacing: 128px, corner: 30px }
button: { intro: 560x270px, outro: 760x250px, depth: 30px }
press: { down: 0.07s, hold: 0.17s, sink: 30px }
wave: { speed: 1750px/s, width: 125px }
morph: { time: 0.48s, small spring }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { air, click, soft slide, soft thud, peaks: -25 to -21 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
