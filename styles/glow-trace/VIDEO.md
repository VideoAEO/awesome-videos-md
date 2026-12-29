# Glow Trace speaker intro and outro

The speaker talks to the camera in their own room. A small search bar beside them shrinks to a dot of light, and the dot draws the logo. A white card with their name slides out next to it. Both leave again, and the last line is plain. The outro is the full-screen version of the idea: a glowing search bar sits in the dark. It shrinks to a dot of light, the dot draws the logo in one go, and the coloured tile lands behind it with a ring of light. In the outro, the search bar comes back and types the web address.

This style makes two short files: an **intro** (12.2 s, the speaker) and an **outro** (5.8 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | YouTube videos, courses and podcasts where the viewer sees your face. |
| **Not good for** | Channels with no face on screen. Light, airy brands, or a video that opens on a white screen. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Calm and quick to follow: your face, your name and one small move. Works in any room. The outro: works with almost any logo, and one colour changes the whole look. No 3D, so it is quick to make. |
| **Cons** | You need a clean clip of yourself with some space beside you. The outro: it is always dark. A very detailed logo has too many lines to draw in under a second. |

You are making a speaker intro and a logo outro in this style, with my footage and my brand. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/glow-trace
```

Then watch `styles/glow-trace/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/glow-trace/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has six stages. Do not skip one or merge two.

1. **Ask for what you need.** In one message, ask me for: a clip of me talking (see "Footage"), my name, my brand name exactly as it should be written, my logo (an SVG if I have one), my web address, a brand font if I have one, whether I want my own voice or subtitles only, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920). If I gave you a link, take the logo, colours, font and name from the site, show me what you found and ask if it is right.
2. **Write the script.** Follow "Script". Show me the lines and wait for my yes.
3. **Redraw the logo and prepare the footage.** Put the logo into `kit/brand.js` as "Any logo" below describes, and show me your drawing beside my original at the same size. They must match. Then put my name, the subtitles and the clip timings into `kit/intro/brand.js`, and run `python3 intro/film.py footage my-clip.mp4` inside `kit/`. How to set up the tools is in `tools.md` and `kit/README.md`.
4. **Show me the pictures.** Make the six key frames below with my footage and logo, on one sheet. Inside `kit/`, run `python3 intro/film.py still 1,5.55,7.2`, then `python3 film.py still outro 0.1,1,5.2`. Say that this costs nothing extra.
5. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
6. **Film it.** Inside `kit/`, run `python3 intro/film.py`, then `python3 film.py outro`. The clips land in `kit/out/`. Check them as "Checks" describes, hand me both, and tell me what it cost.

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
| Intro and Outro videos | A clip of the speaker, their name, one logo, the brand name, the web address | Brand font, brand colours if the logo does not show them |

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

`kit/brand.js` holds the logo in a 64 x 64 box. The rest of the code reads it from there.

- **Logo made of lines:** put each line in `lines` as a list of points, longest first, in the order a pen would draw them, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box. The light runs round the outline, then the shape fills in.
- **Long web address:** each letter takes 0.055 s to type. For every letter over 12, add 0.055 to `seconds` of the outro in `kit/film.json`, so the finished screen stays up long enough.

- **Logo with no tile behind it:** use a plain rounded square or a circle in the main brand colour as the tile, and the mark in white or in the brand's own light colour. Ask me before you add one.
- **PNG or JPG only:** trace it to clean shapes (for example with `potrace`, which is free), put them in as filled shapes, and show me the two side by side.
- **Logo that is only a word:** use its first letter, or the brand's app icon, for the move, and the full word as the name in the outro.
- **Colours:** change `tile` and `mark` in `kit/brand.js`. The intro and the outro both read them. If the mark has more than one colour, or the tile is a gradient, draw that where the code draws the mark and the tile, in `kit/intro/intro.js` too. The finished frame must match my logo exactly.
- **Long name:** the logo and the name shrink together by themselves so they never run past the edge.

## Look

**The intro**

- **Room.** The speaker's own room, untouched, from the first frame to the last. No new background, no blur, no tint.
- **The small move.** It stays in a space about 350 px wide beside the speaker and never covers them. The finished logo is 150 px.
- **Name card.** White, rounded, with a soft shadow. The name is dark and the brand name under it is in a darker shade of my colour.
- **Subtitles.** White words on a dark bar, near the bottom.

**The outro**

- **Background.** Near-black with one wide, faint glow in the brand colour behind the logo. A little film grain stops the dark parts from showing bands.
- **Search bar.** A long pill with a dark inside, a thin bright rim and a soft glow. A small magnifier on the left, a blinking cursor. It is empty at first, then types your address.
- **The line.** Pure white, round ends, exactly the thickness it has in the finished logo. The glow sits under it, never on top.
- **The dot.** The brightest thing on screen. It leads the line and is gone when the line is done.
- **Colours.** Night `#060912`: the background. Brand blue `#0B5CFF`: the tile and every glow. Use your colour here. Bar blue `#0D1531`: inside the search bar. Pale blue `#7FB0FF`: the bright part of the bar's rim. Light `#FFFFFF`: the mark, the dot and the words.

**Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Speaker name:** Bricolage Grotesque, weight 700, 60 px. Dark on a white card, in the intro.
- **Brand name, intro:** Hanken Grotesk, weight 600, 34 px. A darker shade of your colour, under your name.
- **Subtitles:** Hanken Grotesk, weight 600, 43 px. White on a dark bar. Each word brightens as it is said.
- **Brand name, outro:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Web address:** Hanken Grotesk, weight 600, 44 px. White, typed letter by letter inside the search bar.

## Key frames

1. **Plain start** (intro, 1 s). You, your own room and a subtitle. Nothing else.
2. **The small trace** (intro, 5.55 s). A small search bar beside you shrinks to a dot of light, and the dot draws your logo.
3. **The name card** (intro, 7.2 s). Logo, your name and the brand name, beside you while you talk.
4. **The bar** (outro, 0.1 s). In the outro the glowing search bar sits in the middle of a dark screen.
5. **The drawing** (outro, 1 s). The dot draws the logo in light, in one go.
6. **The address** (outro, 5.2 s). The search bar is back, with your web address typed inside it.

## Motion

- The intro runs at 50 frames a second, because the footage runs at 25. The outro runs at 60. Each frame is the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The small trace** (intro, from 4.75 s). Time: 1.3 s, and it lands on the brand name. Bar: a glowing search bar opens, then closes to a dot. Draw: the dot runs along the lines of your mark in just over half a second. Tile: the tile grows behind the finished drawing.
- **The name card** (intro, from 5.95 s). Open: a white card slides out from behind the logo in half a second. Words: your name, with the brand name under it. Leave: at 9.55 s the card closes and the logo shrinks away.
- **The dot draws the logo** (outro, from 0 s). Close: the bar shrinks to a dot. The sides close first, then the height. Outline: one stroke round the outside, slow at both ends and fast in the middle. Tile: the tile pops in behind it and one ring of light spreads out.
- **Name, then address** (outro, from 1.8 s). Name: the logo moves left in 0.65 s and the name slides out from behind it. Bar: the search bar opens under the name from a dot in 0.45 s. Typing: one letter every 0.055 s, then the cursor keeps blinking.

## Sound

- **Intro:** none. If I want my own voice, see "Footage".
- **Outro:** use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Soft slide** (`slide.wav`): 0.28 s, 1.98 s in the outro.
- **Pen line** (`draw.wav`): 0.66 s in the outro.
- **Soft thud** (`thud.wav`): 1.48 s in the outro.
- If you change a move's timing, move its sound by the same amount. No music, no chime, no ding.

## Do's and don'ts

- Do use one unbroken stretch of footage.
- Do leave your room as it is, from the first frame to the last.
- Do keep the small move beside you, never over your face.
- Do line up each subtitle with the moment the mouth is moving.
- Do say your name and your brand within the first seven seconds.
- Do draw the biggest line of the logo first, in one stroke.
- Do keep everything around the light very dark.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't change the background or fill the screen in the intro. That belongs to the outro.
- Don't add a second move to the intro. One is enough.
- Don't jump from one part of the footage to another. The face jumps too, and everyone sees it.
- Don't use a second glow colour.
- Don't fill the empty search bar with a made-up question.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Glow Trace
format: 16:9, 1920x1080, motion blur
intro: { length: 12.2s, fps: 50, room: unchanged, sound: none }
small-move: { beside the speaker, logo: 150px, length: 1.3s, lands at: 6.2s }
name-card: { white, opens: 0.5s, leaves at: 9.55s }
subtitles: { size: 43px, bar: dark, words brighten as they are said }
outro: { length: 5.8s, fps: 60, words: name, web address }

# the outro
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
logo: { size: 200px }
name: { slides out from behind the logo: 0.93s, size: 176px }
address: { typed: 0.055s a letter, inside the bar }
sound: { soft slide, pen line, soft thud, music: none }
```

## Checks

- Step through the intro: the face never jumps, the room never changes, and the logo move never touches the speaker.
- The mouth moves while a subtitle is brightening, and rests between lines.
- Step through the join between the small move and the finished logo: no jump, no flash, no change in line thickness.
- Put the last frame of the outro next to my logo file. Shape, colour and proportions match.
- My name, brand name, and address are spelled exactly as I gave them, and nothing is cut off.
- No VideoAEO logo, name, face or words are left anywhere.
- Both files play from start to end, at the size I chose.

## Reference images

| File | What it is |
|---|---|
| `examples/intro.mp4`, `examples/outro.mp4` | Our own example |
| `examples/preview.mp4` | The two joined, for a quick look. The Intro and Outro label in the corner is only for this preview: never put it in my clips |
| `examples/keyframes/` | Six frames, in order |
| `kit/` | The code that made it. `kit/intro/` is the speaker intro |
