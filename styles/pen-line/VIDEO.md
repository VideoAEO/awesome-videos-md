# Pen Line logo intro and outro

A thick coloured line sweeps across the screen and makes a big loop. It straightens out and writes the logo in one go, without lifting, while its tail catches up. Then the ink spreads out from the line until it fills the tile. In the outro, the same pen writes the name letter by letter.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Logos with dozens of small parts, or a hard, technical look. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | It feels hand made, and people watch the line to see what it will become. Very light to make. |
| **Cons** | The route over your logo and the letters of your name have to be planned by Claude, which takes a little longer. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pen-line
```

Then watch `styles/pen-line/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pen-line/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

- **Logo made of lines:** put each line in `lines`, and its thickness in `width`. Then write `pen`: one list of points that goes over every line without lifting. Its first point is where the pen arrives, coming in flat from the right, so start at the right-hand end of a low line if there is one. Going back over a line is fine. If one route is not possible, leave `pen` empty and the pen draws `lines` one after the other.
- **Logo made of filled shapes:** leave `lines` and `pen` empty and paste each path's `d` into `shapes`, scaled to the box. The pen draws the outlines, then the shapes fill in.
- **The name:** the pen follows a middle line for each letter, listed in `SK` in `kit/scene.js`. It only has V, i, d, e, o, A, E and O, fitted to our font. Add the letters of my name, fitted to my font. A letter that is missing is simply wiped in, which looks plainer.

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

- **Background.** Paper white, a touch greyer at the edges. No paper texture.
- **The line.** One solid colour, round ends, smooth curves, with a soft shadow just below it so it lifts off the page.
- **The tip.** The last part of the line is paler, like fresh ink, and blends into the main colour.
- **The ink.** It grows evenly from the line on all sides and stops dead at the edge of the tile.
- **Colours.** Brand blue `#0B5CFF`: the line and the tile. Use your colour here. Fresh ink `#85AEFF`: the tip of the pen. Paper `#F8F8F7`: the background. Paper edge `#E9ECF2`: the edges of the background. White `#FFFFFF`: the mark on the tile. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The sweep** (intro, 0.4 s). The view is close, the line is thick and its tip is pale.
2. **The loop** (intro, 0.7 s). The line crosses itself. The view has pulled back and the line is thinner.
3. **Writing** (intro, 1.22 s). The tip draws the logo while the tail is still catching up.
4. **The ink spreads** (intro, 1.85 s). The line turns white and its ink grows out to the edges of the tile.
5. **The name** (outro, 2.75 s). The pen writes each letter. Fresh ink is pale, then it dries dark.
6. **The end card** (outro, 5.2 s). Logo, name, tagline and web address, holding still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The flight** (intro, from 0 s). Start: the line is already on screen on the first frame. Width: it is almost three times as thick at first and thins to the exact line of the logo. View: it starts close and follows the tip, then pulls back over one second. Tail: from 0.34 s the tail follows, so the line never fills the screen.
- **Writing the logo** (intro, from 0.95 s). Route: one path goes over every line of the logo without lifting. It goes back over a line where it has to. Speed: the pen slows down as it arrives and stops softly after 0.72 s. Tip: the pale tip fades to the brand colour as the pen stops.
- **The ink fills the tile** (intro, from 1.55 s). Spread: the line grows outwards for 0.46 s and stops at the edge of the tile. Swap: at the same time a white line grows inside it, so the mark never disappears. Settle: the tile swells by 7% and comes back.
- **The name is written** (outro, from 2.2 s). Slide: the logo shrinks to 200 px and moves left in 0.58 s. Letters: each letter is written along its own middle line. The next one starts before the last is done. Colour: pale, then the brand colour, then dark ink.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): intro at 0 s, outro at 0 s.
- **Pen line** (`draw.wav`): intro at 0.95 s, outro at 0.9 s, outro at 2.38 s.
- **Soft thud** (`thud.wav`): intro at 1.82 s, outro at 1.76 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do plan the route first, so the pen covers every line in one go.
- Do keep the loop big and round, with no corners.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't let the line wobble. It should feel sure of itself.
- Don't use more than one pen colour.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Pen Line
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.6s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the pale tip is made from it
  tip: "#85AEFF"
  background: ["#FFFFFF", "#F8F8F7", "#E9ECF2"]   # middle to edges
  ink: "#2F2A28"
line: { ends: round, starts: 2.7x the logo's line, ends: the logo's exact line, soft shadow below }
flight: { length: 1.0s, one loop, view starts at 1.75x and pulls back }
write: { length: 0.72s, slows to a stop, never lifts }
ink: { spreads: 0.46s, overshoot: 7% }
logo: { intro: 330px, outro: 330px then 200px }
name: { written: 0.8s, overlap between letters: yes, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { long sweep, pen line, soft thud, peaks: -24 to -20 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
