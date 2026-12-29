# Paper Unfold speaker intro and outro

The speaker talks to the camera in their own room. A small folded sheet opens beside them, twice, and shows the logo. A white card with their name slides out next to it. Both leave again, and the last line is plain. The outro is the full-screen version of the idea: a small packet of folded paper lies on a warm, pale desk. It opens in four quick folds, pale on the outside and bright on the inside. The last flap brings a strip of white paper with it, and the strip folds over at each corner until it has made the mark. The view turns to face you and the paper becomes the flat logo.

This style makes two short files: an **intro** (12.2 s, the speaker) and an **outro** (5.9 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | YouTube videos, courses and podcasts where the viewer sees your face. |
| **Not good for** | Channels with no face on screen. Loud, fast brands, or a mark so detailed that a fold through it looks messy. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Calm and quick to follow: your face, your name and one small move. Works in any room. The outro: feels made by hand. The logo is built in front of you, so people keep watching. |
| **Cons** | You need a clean clip of yourself with some space beside you. The outro: the folding strip only works for marks made of straight lines. Other marks are printed on the paper. |

You are making a speaker intro and a logo outro in this style, with my footage and my brand. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/paper-unfold
```

Then watch `styles/paper-unfold/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/paper-unfold/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has six stages. Do not skip one or merge two.

1. **Ask for what you need.** In one message, ask me for: a clip of me talking (see "Footage"), my name, my brand name exactly as it should be written, my logo (an SVG if I have one), my web address, a tagline and brand font if I have them, whether I want my own voice or subtitles only, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920). If I gave you a link, take the logo, colours, font and name from the site, show me what you found and ask if it is right.
2. **Write the script.** Follow "Script". Show me the lines and wait for my yes.
3. **Redraw the logo and prepare the footage.** Put the logo into `kit/brand.js` as "Any logo" below describes, and show me your drawing beside my original at the same size. They must match. Then put my name, the subtitles and the clip timings into `kit/intro/brand.js`, and run `python3 intro/film.py footage my-clip.mp4` inside `kit/`. How to set up the tools is in `tools.md` and `kit/README.md`.
4. **Show me the pictures.** Make the six key frames below with my footage and logo, on one sheet. Inside `kit/`, run `python3 intro/film.py still 1,5.67,7.2`, then `python3 film.py still outro 0.4,1.6,5.7`. Say that this costs nothing extra.
5. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
6. **Film it.** Inside `kit/`, run `python3 intro/film.py`, then `python3 film.py outro`. The clips land in `kit/out/`. Check them as "Checks" describes, hand me both, and tell me what it cost.

## Recommended tools

| Job | Tool | Free or paid |
|-----|------|--------------|
| The agent | **Claude** (Claude Code) | Paid, required |
| Draws the intro | A web page drawn in headless Chrome with Playwright, starting from `kit/` | Free, required |
| Draws the outro | three.js in headless Chrome with Playwright | Free, required |
| Loads the 3D library | Node.js (npm) | Free, required |
| Joining frames and sound | ffmpeg | Free, required |

No image, video or voice model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** intro and outro videos.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Intro and Outro videos | A clip of the speaker, their name, one logo, the brand name, the web address | Tagline, brand font, brand colours if the logo does not show them |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`. This intro and outro can go on either end of it.

## Footage

- One person, talking to a camera that does not move. 1920x1080 or larger, and 16:9.
- 15 to 35 seconds. The intro uses about 14 seconds of it.
- Head and shoulders, with some empty space beside the head for the logo and the name. Ours is on the right. If the space is on the other side, change `logoSpot` in `kit/intro/brand.js`.
- A plain room is fine. Nothing is cut out or repainted, so no green screen is needed.
- A clip made with an avatar tool works too, if it is an avatar of the speaker and they agreed to it.

**Never cut inside the clip.** Use one unbroken stretch, from the first frame to the last. In `kit/intro/brand.js`, `clip` pairs a second in the finished file with a second in the footage. Between two pairs the speed is even.

- **Subtitles only:** find the silent pauses in the footage (`ffmpeg -i my-clip.mp4 -af silencedetect=-35dB:0.2 -f null -`). Pick a stretch where the talking roughly fits the script. Run a silent pause up to about 2.5 times faster to close the gap. Leave the talking at normal speed.
- **With my voice:** play the footage at normal speed all the way. Move the subtitles to fit my words, and set `land` and `out` in `logoSpot` so the logo is finished as I say the brand name. Then add the sound of the same stretch with ffmpeg.

## Script

Keep it short and plain. Our example, with its timings:

| When | Words |
|---|---|
| 0.1 to 1.65 s | I’m going to do the intro now. |
| 2.35 to 3.4 s | You’re the expert. |
| 3.5 to 5.4 s | So why aren’t you on YouTube? |
| 5.95 to 7.35 s | I’m Andy from VideoAEO. |
| 7.65 to 9.75 s | We turn what you’ve already written |
| 10.05 to 11.9 s | into YouTube videos, done for you. |

The pattern: a plain opening line, something true about the viewer, the question it leads to, who I am, what I do for them. Write new words for my business. Do not reuse ours, and do not invent results or numbers.

## Any logo

`kit/brand.js` holds the logo in a 64 x 64 box. The code cuts the paper and the strip from it.

- **Logo made of straight lines:** put each line in `lines` as a list of corner points, longest first, and its thickness in `width`. Each straight piece becomes one piece of the folding strip.
- **Logo with curved lines:** turn the lines into filled shapes. A strip folds at corners and cannot follow a curve.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. For several colours, write `{ d: '...', colour: '#...' }`. The mark is printed on the inside of the paper, and the clip can be about 0.7 s shorter: lower `flat` in `kit/scene.js` and the length in `kit/film.json`.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`. The intro and the outro both read them. If the mark has more than one colour, or the tile is a gradient, draw that where the code draws the mark and the tile, in `kit/intro/intro.js` too. The finished frame must match my logo exactly.
- **Long name:** the intro makes the name card smaller by itself. In the outro, if the logo and the name together are wider than 1650 px, make both smaller by the same amount (the sizes at the top of `outro()` in `kit/scene.js`).

## Look

**The intro**

- **Room.** The speaker's own room, untouched, from the first frame to the last. No new background, no blur, no tint.
- **The small move.** It stays in a space about 350 px wide beside the speaker and never covers them. The finished logo is 150 px.
- **Name card.** White, rounded, with a soft shadow. The name is dark and the brand name under it is in a darker shade of my colour.
- **Subtitles.** White words on a dark bar, near the bottom.

**The outro**

- **Background.** A warm, creamy desk, lighter towards the upper left. Nothing else on it.
- **Paper.** Matte and stiff, with sharp folds. Very faint fibres and crease lines, just enough to feel real.
- **Light.** One soft light from the upper left. A flap gets darker as it turns away from the light and throws a soft shadow.
- **Strip.** White paper, as wide as the lines of the finished mark, with round ends.
- **Colours.** Brand blue `#0B5CFF`: the inside of the paper. Use your colour here. Paper back `#A2C1FF`: the outside of the paper, seen while it is folded. White `#FFFFFF`: the paper strip that makes the mark. Desk `#F8F3EA`: the background. Desk edge `#E6DCCB`: the corners of the background. Ink `#2F2A28`: name and tagline.

**Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Speaker name:** Bricolage Grotesque, weight 700, 60 px. Dark on a white card, in the intro.
- **Brand name, intro:** Hanken Grotesk, weight 600, 34 px. A darker shade of your colour, under your name.
- **Subtitles:** Hanken Grotesk, weight 600, 43 px. White on a dark bar. Each word brightens as it is said.
- **Brand name, outro:** Bricolage Grotesque, weight 700, 176 px. Ink on light, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. Ink on light, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. The darker brand blue, under the tagline.

## Key frames

1. **Plain start** (intro, 1 s). You, your own room and a subtitle. Nothing else.
2. **The small sheet** (intro, 5.67 s). A small folded sheet opens beside you, twice, and shows your logo.
3. **The name card** (intro, 7.2 s). Logo, your name and the brand name, beside you while you talk.
4. **The packet** (outro, 0.4 s). In the outro a sheet of thick paper unfolds on a warm desk.
5. **The strip** (outro, 1.6 s). A strip of white paper folds round the corners and makes the mark.
6. **The end card** (outro, 5.7 s). The logo, the name, the tagline and the address.

## Motion

- The intro runs at 50 frames a second, because the footage runs at 25. The outro runs at 60. Each frame is the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The small sheet** (intro, from 5 s). Time: 1.05 s, and it lands on the brand name. First fold: a quarter sheet opens into a half. It is pale on the outside. Second fold: the bottom half swings down and your logo is inside. Turn: the sheet starts a little crooked and ends straight.
- **The name card** (intro, from 5.95 s). Open: a white card slides out from behind the logo in half a second. Words: your name, with the brand name under it. Leave: at 9.55 s the card closes and the logo shrinks away.
- **Four folds and a strip** (outro, from 0 s). Folds: four of them. Each one doubles the size of the paper. Corners: the strip turns over at each corner, like folding a real ribbon. Overlap: the next flap starts to lift just before the last one is flat.
- **Turning to face you** (outro, from 1.5 s). Tilt: the paper starts tilted and turns until it faces you. Size: it is twice the final size while the strip is folding, then it moves away from you. Flat: the paper fades into the flat logo in 0.24 s, so the colours match your brand files.
- **Name, tagline, address** (outro, from 2.3 s). Logo: it moves left and gets smaller in 0.68 s. Name: it slides out from behind the logo. Lines: the tagline rises into place, and the address follows 0.25 s later.

## Sound

- **Intro:** none. If I want my own voice, see "Footage".
- **Outro:** use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): 0.05 s, 0.78 s, 2.52 s in the outro.
- **Soft thud** (`thud.wav`): 2.25 s in the outro.
- If you change a move's timing, move its sound by the same amount. No music, no chime, no ding.

## Do's and don'ts

- Do use one unbroken stretch of footage.
- Do leave your room as it is, from the first frame to the last.
- Do keep the small move beside you, never over your face.
- Do line up each subtitle with the moment the mouth is moving.
- Do say your name and your brand within the first seven seconds.
- Do keep the paper stiff, with sharp folds and faint creases.
- Do make the outside of the paper paler than the inside, so the last fold has something to show.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't change the background or fill the screen in the intro. That belongs to the outro.
- Don't add a second move to the intro. One is enough.
- Don't jump from one part of the footage to another. The face jumps too, and everyone sees it.
- Don't bend the paper like cloth.
- Don't add other objects to the desk.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Paper Unfold
format: 16:9, 1920x1080, motion blur
intro: { length: 12.2s, fps: 50, room: unchanged, sound: none }
small-move: { beside the speaker, logo: 150px, length: 1.05s, lands at: 6.2s }
name-card: { white, opens: 0.5s, leaves at: 9.55s }
subtitles: { size: 43px, bar: dark, words brighten as they are said }
outro: { length: 5.9s, fps: 60, words: name, tagline, web address }

# the outro
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the paper's back is made from it
  paper-back: "#A2C1FF"
  desk: ["#FFFDF9", "#F8F3EA", "#E6DCCB"]   # middle to edges
  ink: "#2F2A28"
paper: { stiff, matte, faint fibres and creases, soft shadow to the lower right }
folds: { count: 4, each: 0.32 to 0.45s, slow-fast-slow }
strip: { turns over at each corner: 0.34s, gap: 0.135s }
flat: { fades into the flat logo: 0.24s }
logo: { size: 200px }
name: { slides out from behind the logo: 0.94s, size: 176px }
lines: { rise: 0.6s, gap: 0.25s }
sound: { soft slide, soft thud, music: none }
```

## Checks

- Step through the intro: the face never jumps, the room never changes, and the logo move never touches the speaker.
- The mouth moves while a subtitle is brightening, and rests between lines.
- Step through the join between the small move and the finished logo: no jump, no flash, no change in line thickness.
- Put the last frame of the outro next to my logo file. Shape, colour and proportions match.
- My name, brand name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name, face or words are left anywhere.
- Both files play from start to end, at the size I chose.

## Reference images

| File | What it is |
|---|---|
| `examples/intro.mp4`, `examples/outro.mp4` | Our own example |
| `examples/preview.mp4` | The two joined, for a quick look. The Intro and Outro label in the corner is only for this preview: never put it in my clips |
| `examples/keyframes/` | Six frames, in order |
| `kit/` | The code that made it. `kit/intro/` is the speaker intro |
