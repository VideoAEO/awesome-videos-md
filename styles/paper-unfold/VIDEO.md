# Paper Unfold logo intro and outro

A small packet of folded paper lies on a warm, pale desk. It opens in four quick folds, pale on the outside and bright on the inside. The last flap brings a strip of white paper with it, and the strip folds over at each corner until it has made the mark. The view turns to face you and the paper becomes the flat logo.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.9 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Loud, fast brands, or a mark so detailed that a fold through it looks messy. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Feels made by hand. The logo is built in front of you, so people keep watching. |
| **Cons** | The folding strip only works for marks made of straight lines. Other marks are printed on the paper. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/paper-unfold
```

Then watch `styles/paper-unfold/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/paper-unfold/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The code cuts the paper and the strip from it.

- **Logo made of straight lines:** put each line in `lines` as a list of corner points, longest first, and its thickness in `width`. Each straight piece becomes one piece of the folding strip.
- **Logo with curved lines:** turn the lines into filled shapes. A strip folds at corners and cannot follow a curve.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. For several colours, write `{ d: '...', colour: '#...' }`. The mark is printed on the inside of the paper, and the clip can be about 0.7 s shorter: lower `flat` in `kit/scene.js` and the length in `kit/film.json`.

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

- **Background.** A warm, creamy desk, lighter towards the upper left. Nothing else on it.
- **Paper.** Matte and stiff, with sharp folds. Very faint fibres and crease lines, just enough to feel real.
- **Light.** One soft light from the upper left. A flap gets darker as it turns away from the light and throws a soft shadow.
- **Strip.** White paper, as wide as the lines of the finished mark, with round ends.
- **Colours.** Brand blue `#0B5CFF`: the inside of the paper. Use your colour here. Paper back `#A2C1FF`: the outside of the paper, seen while it is folded. White `#FFFFFF`: the paper strip that makes the mark. Desk `#F8F3EA`: the background. Desk edge `#E6DCCB`: the corners of the background. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The packet** (intro, 0.02 s). The sheet is folded four times, and the first flap is already lifting.
2. **Opening** (intro, 0.7 s). The third fold swings up. You still only see the pale outside.
3. **The inside** (intro, 1.09 s). The last flap turns over and shows the bright side, with the first piece of the strip.
4. **The strip** (intro, 1.4 s). A white paper strip turns over at each corner of the mark.
5. **The logo** (intro, 2.7 s). Flat, facing you, exactly as in your brand files.
6. **The end card** (outro, 5.7 s). The logo, the name, the tagline and the address.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **Four folds** (intro, from 0 s). Order: down, right, up, then left. Each fold doubles the size of the paper. Speed: each one takes 0.32 to 0.42 s, slow at both ends and fast in the middle. Overlap: the next flap starts to lift just before the last one is flat.
- **The strip makes the mark** (intro, from 1.0 s). Corners: the strip turns over at each corner, like folding a real ribbon. Timing: each piece takes 0.34 s and starts 0.135 s after the one before. Back: the back of the strip is a very pale blue, so you can see it turn.
- **Turning to face you** (outro, from 1.5 s). Tilt: the paper starts tilted and turns until it faces you. Size: it is twice the final size while the strip is folding, then it moves away from you. Flat: the paper fades into the flat logo in 0.24 s, so the colours match your brand files.
- **Name, tagline, address** (outro, from 2.3 s). Logo: it moves left and gets smaller in 0.68 s. Name: it slides out from behind the logo. Lines: the tagline rises into place, and the address follows 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): intro at 0.04 s, intro at 0.68 s, intro at 1.15 s, outro at 0.05 s, outro at 0.78 s, outro at 2.52 s.
- **Soft thud** (`thud.wav`): intro at 2.0 s, outro at 2.25 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep the paper stiff, with sharp folds and faint creases.
- Do make the outside of the paper paler than the inside, so the last fold has something to show.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't bend the paper like cloth.
- Don't add other objects to the desk.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Paper Unfold
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.9s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the paper's back is made from it
  paper-back: "#A2C1FF"
  desk: ["#FFFDF9", "#F8F3EA", "#E6DCCB"]   # middle to edges
  ink: "#2F2A28"
paper: { stiff, matte, faint fibres and creases, soft shadow to the lower right }
folds: { count: 4, each: 0.32 to 0.45s, slow-fast-slow }
strip: { turns over at each corner: 0.34s, gap: 0.135s }
view: { starts tilted, faces you by 2.1s in the intro }
flat: { fades into the flat logo: 0.24s }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { soft slide, soft thud, peaks: -23 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
