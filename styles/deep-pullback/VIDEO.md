# Deep Pullback logo intro and outro

The first frame is inside the logo: a wall of brand colour and parts of the mark. The view pulls back fast and turns, paler copies of the tile fan out behind it, then they all fold into the tile and leave the logo small and still on a warm white page.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.2 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Brands with a black or white logo and no colour. There is nothing to fill the screen with. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Fills the screen with your colour from the first frame, and ends clean and light. No 3D, so it is quick to make. |
| **Cons** | The first frame is abstract, so people only see the logo after about half a second. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/deep-pullback
```

Then watch `styles/deep-pullback/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/deep-pullback/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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
- **Always change `START` in `kit/scene.js`.** It is the point where the view begins, in the same box. Pick a spot of tile colour right beside the mark, then check the first frame: it should show a lot of tile colour with parts of the mark in it, so there is something to see.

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

- **Page.** One flat warm white. No gradient, no texture you can notice.
- **Tile.** Flat brand colour at the end. While the view is close, soft lighter and darker patches move inside it, so the big area of colour never looks dead.
- **Copies.** Same shape as the tile, no outlines, no shadows, each one paler than the last.
- **Shadow.** One soft shadow under the finished tile, in a dark shade of the brand colour.
- **Colours.** Brand blue `#0B5CFF`: the tile. Use your colour here. Copy 1 `#5C96FF`: the first copy behind the tile. Copy 2 `#94BBFF`: the second copy. Copy 3 `#BCD5FF`: the third copy. Copy 4 `#DBE8FF`: the fourth copy. Copy 5 `#EEF4FF`: the fifth and biggest copy. Warm white `#FAF8F7`: the page. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **Inside the logo** (intro, 0.03 s). In the intro the view starts at 30 times the logo's final size. You see colour and parts of the mark.
2. **The mark appears** (intro, 0.4 s). The view has turned and pulled back enough to read the shape.
3. **The copies** (intro, 0.72 s). Paler copies of the tile sit behind it, each one turned a little more.
4. **Folding in** (intro, 1.25 s). The copies close into the tile, the biggest one first.
5. **The name** (outro, 2.05 s). The tile moves left and the name slides out from behind it.
6. **The end card** (outro, 5.0 s). Logo, name, tagline and web address, all still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The pull back** (intro, from 0 s). Zoom: in the intro, from 30 times the final size down to actual size in 1.75 s, very fast at first. Turn: the view turns 66 degrees on the way and lands level. Colour: soft light and dark patches drift inside the tile, then settle into one flat colour.
- **The copies fold in** (intro, from 0.75 s). Fan: five copies, up to almost five times the tile's size, each a little paler and more turned. Close: they start to shrink about 0.04 s apart, the biggest one first. Tuck: each one ends just smaller than the tile, so it hides behind it.
- **The landing** (intro, from 1.35 s). Pop: the tile swells by 5% as the last copy closes, then rests. Shadow: a soft shadow in a dark shade of the brand colour fades in under it.
- **Name and lines** (outro, from 1.6 s). Name: the tile moves left in 0.68 s and the name slides out from behind it. Lines: the tagline rises into place at 2.7 s, the web address 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): intro at 0 s, outro at 0 s.
- **Soft thud** (`thud.wav`): intro at 1.58 s, outro at 1.58 s.
- **Soft slide** (`slide.wav`): outro at 1.76 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do begin on a spot where the logo's colour meets the mark, so the first frame has an edge in it.
- Do slow the pull back down gently. Most of it is over in the first half second.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't begin on a flat colour with nothing to see.
- Don't leave a copy showing behind the finished tile.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Deep Pullback
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.2s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the copies are made from it
  copies: ["#5C96FF", "#94BBFF", "#BCD5FF", "#DBE8FF", "#EEF4FF"]
  page: "#FAF8F7"
  ink: "#2F2A28"
pull-back: { zoom: 30x to 1x, time: 1.75s, turn: 66deg to 0, fast start, long soft end }
copies: { sizes: [1.34, 1.82, 2.5, 3.5, 4.9], fold in: 0.88s to 1.7s, biggest first, 0.035-0.05s apart }
landing: { swell: 5%, shadow: soft, brand colour }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.97s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { long sweep, soft thud, soft slide, peaks: -22 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
