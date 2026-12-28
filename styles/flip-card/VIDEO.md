# Flip Card logo intro and outro

One rounded card, as thick as a phone, flips in the middle of the screen. Every flip brings a new colour and a new line icon, a ring of short lines jumps out as it lands, and the page floods with a pale version of the card's colour. The last flip goes round twice and lands on the logo. The outro does it with five cards in a row, which flip like falling dominoes and then slide into one.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Serious or formal brands, and brands that do only one thing. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Shows what you do without a single word. Bright, quick and easy to change. |
| **Cons** | The icons need some thought. Weak icons make it look like a template. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/flip-card
```

Then watch `styles/flip-card/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/flip-card/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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
- **The icons** are the list `F` at the top of `kit/scene.js`: a colour and a few SVG lines each. Ask me which five things my brand does and draw one simple icon for each, all with the same line thickness.
- **Card colours:** none of them may be close to the brand colour, or the last card will not stand out.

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

- **Card.** Flat colour on the face, a darker side wall, corners as round as the logo's tile. It gets a little darker as it turns away.
- **Icons.** Dark lines, one thickness, round ends, no fills.
- **Page.** A pale tint of the card's colour. In the intro it grows from the card as a circle, in the outro it crosses the page as a slanted edge.
- **Shadow.** One soft shadow under the finished logo, in a dark shade of the brand colour.
- **Colours.** Brand blue `#0B5CFF`: the last card, the logo. Use your colour here. Coral `#FF7058`: video card. Yellow `#FFC533`: search card. Green `#2FCF92`: answer card. Violet `#9B7BFF`: growth card. Pink `#FF93C0`: share card. Icon ink `#171A33`: the line icons. Page `#F7F8FC`: the clean page at the end.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **Already turning** (intro, 0.0 s). The first card is flipping on the very first frame.
2. **The icon draws** (intro, 0.32 s). The new side is up and its line icon is nearly drawn. Short lines jump out around the card.
3. **The next flip** (intro, 0.9 s). Every flip turns the other way: sideways, then over the top.
4. **The logo** (intro, 1.75 s). The last flip has landed and the mark draws itself.
5. **Five cards** (outro, 0.6 s). The row flips from left to right and the page changes colour with it.
6. **The end card** (outro, 5.5 s). Logo, name, tagline and web address, all still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The flip** (intro, from 0 s). Time: each flip takes 0.34 to 0.40 s and goes a little past flat before it settles. Turn: it turns sideways, then over the top, then sideways again. Icon: the lines start to draw as soon as the new side shows, and are done 0.3 s later.
- **The last flip** (intro, from 1.15 s). Spin: one full turn in 0.64 s, passing one more card on the way. Shrink: the card goes from 470 to 330 pixels while it turns. Mark: the logo draws itself as the card comes round.
- **The row** (outro, from 0 s). Wave: five cards flip one after another, less than a tenth of a second apart. Page: a slanted edge of the next colour crosses the page with the flips. Twice: the second wave starts 0.56 s after the first and turns the other way.
- **Five into one** (outro, from 1.35 s). Gather: the cards slide behind the middle one in half a second. Logo: the middle card turns once more and lands on the logo at 2.5 s. Name: the logo moves left in 0.68 s and the name slides out from behind it. Lines: the tagline rises into place at 3.7 s, the web address 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): intro at 0.36 s, intro at 0.78 s, outro at 0.28 s, outro at 0.84 s.
- **Air** (`air.wav`): intro at 1.16 s, outro at 1.8 s.
- **Soft thud** (`thud.wav`): intro at 1.7 s, outro at 2.34 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do pick icons for the things you really do, one per card.
- Do keep the brand colour for the last card only.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't put words on the cards.
- Don't flip every card the same way. The change of direction keeps it lively.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Flip Card
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, last card only
  cards: ["#FF7058", "#FFC533", "#2FCF92", "#9B7BFF", "#FF93C0"]
  page tint: 26% card colour, 74% white
  icon: "#171A33"
  page at the end: "#F7F8FC"
card: { size: 470px, outro: 296px, thickness: 7% of its width, corner: same as the logo tile }
flip: { time: 0.34-0.40s, past flat then settles, turns sideways then over the top }
icon: { line drawn in 0.3s, thickness: 5% of the icon }
last flip: { full turn, 0.64s }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { soft slide, air, soft thud, peaks: -24 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
