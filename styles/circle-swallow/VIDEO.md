# Circle Swallow logo intro and outro

A wall of bright cards slides past. A small ball of brand colour arrives, swells over the whole picture and lets you see the wall through a cut-out of the logo. Then the ball shrinks fast, the cards spin into the middle of the mark, the ball gulps, turns into the logo's own tile and sits on a clean page.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.4 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Very quiet, minimal brands. It is loud and playful. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Works as a transition: it can start on top of the last shot of your video. Very strong colour. |
| **Cons** | A very thin logo shows less of the scene, so the trick is harder to see. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/circle-swallow
```

Then watch `styles/circle-swallow/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/circle-swallow/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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
- **The scene** is a wall of blank cards drawn in `kit/scene.js`. Ask me what should be in it: my product screens, my video thumbnails, or the last shot of my video. Put them in place of the cards. Keep it bright and not too close to the brand colour.
- **Thin marks:** if little of the scene shows through at full cover, raise `BIG` in `kit/scene.js`.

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

- **Scene.** Rows of white-edged cards on a soft warm background, tilted, sliding in opposite directions. Simple shapes only: play buttons, bars, sound waves. No words.
- **Ball.** One flat colour, no shine. A soft shadow only while it is small.
- **Cut-out.** The mark is a clean hole with sharp edges.
- **Shadow.** One soft shadow under the finished logo, in a dark shade of the brand colour.
- **Colours.** Brand blue `#0B5CFF`: the ball and the logo. Use your colour here. Coral `#FF7A59`: cards. Yellow `#FFC23D`: cards. Green `#21C08B`: cards. Violet `#8B6CFF`: cards. Pink `#FF8FB8`: cards. Page `#F5F7FC`: the clean page at the end. Ink `#2F2A28`: name and tagline.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **The ball arrives** (intro, 0.03 s). The wall of cards is sliding, and the ball is already flying in.
2. **The swell** (intro, 0.62 s). The ball is growing. The scene shows through the mark.
3. **Full cover** (intro, 0.95 s). The ball is bigger than the screen. Only the cut-out shows the scene.
4. **The swallow** (intro, 1.35 s). The page behind is clean now. What is left of the scene is inside the mark.
5. **The name** (outro, 2.6 s). The logo moves left and the name slides out from behind it.
6. **The end card** (outro, 5.0 s). Logo, name, tagline and web address, all still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The swell** (intro, from 0 s). Arrive: the ball flies in from the left and is in the middle by 0.3 s. In the outro it drops from the top and bounces once. Grow: from 128 pixels wide to about 5400 in 0.6 s, turning a little on the way. Window: the mark is cut out of the ball, so the scene shows through it.
- **The swallow** (intro, from 0.9 s). Shrink: down to the final size in 0.86 s, fast at first with a soft end. Pull: the cards spin and shrink into the middle of the mark. Swap: the page outside turns clean while the ball covers the whole screen, so nobody sees it change.
- **The gulp** (intro, from 1.4 s). Shape: the circle becomes the logo's own rounded square. Squash: it gets up to 12% wider and flatter for a moment, then settles. Fill: the mark fades from the scene to solid white.
- **Name and lines** (outro, from 1.95 s). Name: the logo moves left in 0.68 s and the name slides out from behind it. Lines: the tagline rises into place at 3.0 s, the web address 0.25 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): intro at 0 s, outro at 2.1 s.
- **Long sweep** (`sweep.wav`): intro at 0.33 s, outro at 0.29 s.
- **Dive** (`dive.wav`): intro at 0.98 s, outro at 0.94 s.
- **Soft thud** (`thud.wav`): intro at 1.76 s, outro at 1.72 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep the scene moving all the way through, also inside the mark.
- Do change the page behind only while the ball covers the whole screen.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't use a scene that is mostly the same colour as the ball.
- Don't slow down in the middle. The swell and the shrink are one move.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Circle Swallow
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.4s, words: name, tagline, web address }
colour:
  brand: "#0B5CFF"          # swap for your brand colour
  cards: ["#FF7A59", "#FFC23D", "#21C08B", "#8B6CFF", "#FF8FB8", "#38B6FF"]
  page: "#F5F7FC"
  ink: "#2F2A28"
scene: { tilted rows of cards, tilt: 11deg, rows slide opposite ways at 250px/s }
swell: { from: 128px, to: 5400px, time: 0.6s, turn: 24deg }
swallow: { time: 0.86s, fast start, soft end }
gulp: { squash: up to 12%, circle to logo tile }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { soft slide, long sweep, dive, soft thud, peaks: -25 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
