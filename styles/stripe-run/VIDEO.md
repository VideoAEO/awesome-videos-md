# Stripe Run logo intro and outro

Five thick stripes of colour race in and fill the screen. The view pulls back and shows the logo at the front, pulling them along. It rolls round a loop, stops in the middle, and the ends of the stripes catch up and disappear into it.

This style makes two short files: an **intro** (3.5 s, logo only) and an **outro** (5.3 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | The start and end of YouTube videos, product demos, courses and podcasts. |
| **Not good for** | Quiet, serious or very traditional brands. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Full of movement from the first frame, and one colour makes the whole look. Quick to film. |
| **Cons** | The logo turns upside down for a moment in the loop. A black, white or grey logo needs a second colour for the stripes. |

You are making a logo intro and outro in this style, with my logo. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/stripe-run
```

Then watch `styles/stripe-run/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/stripe-run/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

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

`kit/brand.js` holds the logo in a 64 x 64 box. The rest of the code reads it from there, and `kit/common.js` makes every other colour from the tile colour.

- **Logo made of lines:** put each line in `lines` as a list of points and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Tile shape:** set `corner`. 16 is a rounded square, 32 is a circle.
- **Black, white or grey tile:** put one of your brand colours in `accent`. The moving parts are mixed from that and the logo stays as it is.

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

- **Background.** One flat, very dark shade of the brand colour. No glow and no pattern.
- **Stripes.** Five flat bands, same width, touching each other. White at one side and dark at the other, with round ends.
- **The logo.** Always at the front, always on top, with a soft shadow on the stripes just behind it.
- **Everything is flat.** The only depth is the shadow under the logo and where the stripes cross.
- **Colours.** Night `#0A1127`: the background. White `#FFFFFF`: the first stripe, the mark and the name. Pale `#BDD3FF`: the second stripe. Sky `#85AEFF`: the third stripe, which leads. Mid `#4180FF`: the fourth stripe. Deep `#073EB1`: the fifth stripe. Brand blue `#0B5CFF`: the logo tile. Use your colour here.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Name:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. A light tint of the brand colour, under the tagline.

## Key frames

1. **The race** (intro, 0.2 s). Five round-ended stripes run in from the left. The middle one is ahead.
2. **The logo in front** (intro, 0.46 s). The screen is full of stripes, and the logo tile comes in at the front of them.
3. **Into the loop** (intro, 0.63 s). The logo rolls over the top of the loop with the stripes bending behind it.
4. **Out of the loop** (intro, 1.2 s). The logo is upright again. The stripes cross over themselves with a soft shadow.
5. **The chase** (outro, 1.55 s). The ends of the stripes run after the logo at slightly different times.
6. **The name** (outro, 4.8 s). Logo, name, tagline and web address, all still.

## Motion

- 60 frames a second, each frame the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The stripes fill the screen** (intro, from 0 s). Start: all five stripes are already moving on the first frame. Order: the middle stripe leads and the outside ones follow, up to 0.16 s behind. Full: the whole screen is covered by 0.4 s, and the logo appears right after.
- **The logo pulls them round** (intro, from 0.4 s). View: the camera pulls back to a sixth of the size in 0.5 s. Roll: the logo turns once, all the way round, following the curve. Overlap: where the stripes cross themselves, the newer part sits on top with a soft shadow.
- **The stripes catch up** (intro, from 0.62 s). Chase: each stripe's end runs along the same path, slow first and then very fast. Hit: the last bits go into the logo at 1.73 s. Give: the logo gets wider for a moment, then settles back to its exact shape.
- **Name, tagline, address** (outro, from 1.9 s). Move: the logo moves left and gets smaller in 0.66 s. Name: the name slides out from behind it in 0.9 s. Lines: the tagline rises into place, and the address follows 0.22 s later.

## Sound

- Use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): intro at 0 s, outro at 0 s.
- **Dive** (`dive.wav`): intro at 0.8 s, outro at 0.72 s.
- **Soft thud** (`thud.wav`): intro at 1.7 s, outro at 1.62 s.
- **Soft slide** (`slide.wav`): outro at 1.96 s.
- If you change a move's timing, move its sound by the same amount.
- No music, no chime, no ding. If I say I will put my own music under the clips, also give me silent versions.

## Do's and don'ts

- Do keep all five stripes the same width, touching, with no gaps.
- Do let the ends of the stripes arrive at different times.
- Do start the move on the very first frame of the intro.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't add a second colour family to the stripes.
- Don't let the stripes stick out past the edge of the logo.
- Don't put words in the intro.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Stripe Run
format: 16:9, 1920x1080, 60 fps, motion blur
intro: { length: 3.5s, words: none }
outro: { length: 5.3s, words: name, tagline, web address }
colour:
  night: "#0A1127"
  brand: "#0B5CFF"          # swap for your brand colour, the stripes are mixed from it
  stripes: ["#FFFFFF", "#BDD3FF", "#85AEFF", "#4180FF", "#073EB1"]
race: { stripes: 5, ends: round, leader: middle, screen full at: 0.4s }
path: { intro: one full loop, outro: U-turn from the right }
ribbon: { width: 80% of the logo, shadow where it crosses }
camera: { pulls back: 0.5s, then moves in slowly until the stripes are gone }
catch_up: { ends run: 1.1s, slow then fast, logo stretches: 7%, then settles }
logo: { intro: 330px, outro: 200px }
name: { slides out from behind the logo: 0.9s, size: 176px }
sound: { long sweep, dive, soft thud, soft slide, peaks: -22 to -19 dB, music: none }
```

## Checks

- Put the last frame of the intro next to my logo file at the same size. Shape, colour and proportions match.
- Something moves on the first frame of the intro, and there are no words in it.
- Step through the join between the move and the finished logo: no jump, no flash, no change in line thickness.
- The name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name or address is left anywhere.
- Both files play from start to end, with sound, at the size I chose.
