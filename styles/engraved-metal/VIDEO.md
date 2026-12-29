# Engraved Metal speaker intro and outro

The speaker talks to the camera in their own room. A light sweeps over a small metal plate beside them, and the plate turns into the logo. A white card with their name slides out next to it. Both leave again, and the last line is plain. The outro is the full-screen version of the idea: the camera is right on top of a dark steel plate with the logo cut into it. A strip of light slides across and the grooves flash. The camera lifts away, the light passes once more, and behind it the steel turns into the brand colour until the plate is the flat logo. In the outro the plate hangs tilted in the dark, spins once and lands as the logo.

This style makes two short files: an **intro** (12.2 s, the speaker) and an **outro** (5.6 s, logo, name and web address). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | YouTube videos, courses and podcasts where the viewer sees your face. |
| **Not good for** | Channels with no face on screen. Playful or very colourful brands, and pages with a white background. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Calm and quick to follow: your face, your name and one small move. Works in any room. The outro: looks like an expensive product film. Real depth, real reflections. |
| **Cons** | You need a clean clip of yourself with some space beside you. The outro: the slowest of the logo styles to film, because every frame is real 3D. |

You are making a speaker intro and a logo outro in this style, with my footage and my brand. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/engraved-metal
```

Then watch `styles/engraved-metal/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/engraved-metal/** It shows each move as a loop with its timing. Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has six stages. Do not skip one or merge two.

1. **Ask for what you need.** In one message, ask me for: a clip of me talking (see "Footage"), my name, my brand name exactly as it should be written, my logo (an SVG if I have one), my web address, a tagline and brand font if I have them, whether I want my own voice or subtitles only, and where the clips will be used (YouTube or a website: 1920x1080; Shorts, Reels or TikTok: 1080x1920). If I gave you a link, take the logo, colours, font and name from the site, show me what you found and ask if it is right.
2. **Write the script.** Follow "Script". Show me the lines and wait for my yes.
3. **Redraw the logo and prepare the footage.** Put the logo into `kit/brand.js` as "Any logo" below describes, and show me your drawing beside my original at the same size. They must match. Then put my name, the subtitles and the clip timings into `kit/intro/brand.js`, and run `python3 intro/film.py footage my-clip.mp4` inside `kit/`. How to set up the tools is in `tools.md` and `kit/README.md`.
4. **Show me the pictures.** Make the six key frames below with my footage and logo, on one sheet. Inside `kit/`, run `python3 intro/film.py still 1,5.62,7.2`, then `SC=40 SPP=16 python plate.py outro 24` (the metal, small and quick), then `python3 film.py still outro 0.4,5`. Say that this costs nothing extra.
5. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
6. **Film it.** Filming the 3D outro can take over an hour, so tell me how long before you start (see `tools.md`). Inside `kit/`, run `python3 intro/film.py`, then `python plate.py outro` in full, then `python3 film.py outro`. Delete the folder `kit/plate/` first, because frames that are already there are skipped. The clips land in `kit/out/`. Check them as "Checks" describes, hand me both, and tell me what it cost.

## Recommended tools

| Job | Tool | Free or paid |
|-----|------|--------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scene) | Paid, required |
| Draws the intro | A web page drawn in headless Chrome with Playwright, starting from `kit/` | Free, required |
| Draws the outro | Blender, run through Python | Free, required |
| Adds the background, the flat logo and the words | Chrome with Playwright | Free, required |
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

`kit/brand.js` holds the logo in a 64 x 64 box. `kit/shapes.py` turns it into the plate and the engraving for Blender, and the page draws the flat one from the same numbers, so they line up.

- **Logo made of lines:** put each line in `lines` as a list of points, and its thickness in `width`. For curves, use enough points that they look smooth.
- **Logo made of filled shapes:** leave `lines` empty and paste each path's `d` into `shapes`, scaled to the box.
- **Very thin lines:** under about 2 units in the box the groove nearly closes. Make the line a little thicker for the metal and tell me.
- **Black or very dark tile:** pick a lighter brand colour for the tile, or the last step has nothing to show.
- Run `python shapes.py` inside `kit/` first, with the Python that has bpy. It says if the shapes are clean.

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

- **Background.** Nearly black with a hint of the brand colour. A faint grey glow above while the lamp is on, a glow in the brand colour once the logo is there.
- **Metal.** Dark brushed steel with fine sideways lines, a thick edge and a small polished bevel on every cut.
- **Light.** One long soft strip that slides across, plus two weak blue lamps that only catch the edges.
- **Focus.** Up close only the part you look at is sharp.
- **Colours.** Brand blue `#0B5CFF`: the finished logo tile. Use your colour here. Night `#010610`: the background, a very dark shade of your colour. Dark steel `#23262D`: the plate in shadow. Lit steel `#B9BECB`: the plate under the light. White `#FFFFFF`: the brightest part of the light, the mark and the words.

**Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Speaker name:** Bricolage Grotesque, weight 700, 60 px. Dark on a white card, in the intro.
- **Brand name, intro:** Hanken Grotesk, weight 600, 34 px. A darker shade of your colour, under your name.
- **Subtitles:** Hanken Grotesk, weight 600, 43 px. White on a dark bar. Each word brightens as it is said.
- **Brand name, outro:** Bricolage Grotesque, weight 700, 176 px. White on dark, letters set close. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 62 px. White on dark, one line. Leave it out if you have none.
- **Web address:** Hanken Grotesk, weight 600, 44 px. White.

## Key frames

1. **Plain start** (intro, 1 s). You, your own room and a subtitle. Nothing else.
2. **The small plate** (intro, 5.62 s). A light sweeps over a small metal plate beside you, and the plate turns into your logo.
3. **The name card** (intro, 7.2 s). Logo, your name and the brand name, beside you while you talk.
4. **The big plate** (outro, 0.4 s). In the outro a real 3D plate hangs tilted in the dark and the light crosses it.
5. **The colour** (outro, 1.6 s). The plate has spun once and the steel turns into your colour.
6. **The end card** (outro, 5 s). Logo, name, tagline and address, held still.

## Motion

- The intro runs at 50 frames a second, because the footage runs at 25. The outro runs at 60. Each frame is the average of several moments inside it. That is what makes fast moves look smooth, so keep it.
- **The small plate** (intro, from 4.9 s). Time: 1.15 s, and it lands on the brand name. Plate: brushed dark steel, with your mark cut into it. Light: one bright strip crosses it from left to right. Colour: the steel fades into your flat logo, in place.
- **The name card** (intro, from 5.95 s). Open: a white card slides out from behind the logo in half a second. Words: your name, with the brand name under it. Leave: at 9.55 s the card closes and the logo shrinks away.
- **One spin** (outro, from 0 s). Light: the strip crosses the tilted plate in just under a second, then fades and leaves it nearly black. Spin: one full turn in 0.94 s. You see the plain back for a moment. Land: it faces you as the colour crosses it.
- **The light finds the name** (outro, from 2 s). Move: the logo shrinks and moves left in 0.6 s. Name: it slides out in dull grey, and the light runs across it until it is white. Lines: the tagline and the address rise in after it.

## Sound

- **Intro:** none. If I want my own voice, see "Footage".
- **Outro:** use the files in `sounds/`. Times and levels are in `kit/film.json`.
- **Long sweep** (`sweep.wav`): 0.0 s in the outro.
- **Air** (`air.wav`): 0.9 s in the outro.
- **Soft thud** (`thud.wav`): 1.92 s in the outro.
- **Soft slide** (`slide.wav`): 2.24 s in the outro.
- If you change a move's timing, move its sound by the same amount. No music, no chime, no ding.

## Do's and don'ts

- Do use one unbroken stretch of footage.
- Do leave your room as it is, from the first frame to the last.
- Do keep the small move beside you, never over your face.
- Do line up each subtitle with the moment the mouth is moving.
- Do say your name and your brand within the first seven seconds.
- Do keep the plate dark until the light reaches it.
- Do let the colour follow the light, so it looks as if the light paints it.
- Do end on your logo exactly as it is in your brand files: same colour, same shape.
- Do keep the finished outro on screen for at least a second and a half.
- Don't change the background or fill the screen in the intro. That belongs to the outro.
- Don't add a second move to the intro. One is enough.
- Don't jump from one part of the footage to another. The face jumps too, and everyone sees it.
- Don't light the whole plate evenly. The shadow is half the look.
- Don't add screws, scratches or dust. The metal is new and clean.
- Don't let any word shake or drift.
- Don't add a chime, a ding or a price.

## Style values

```yaml
style: Engraved Metal
format: 16:9, 1920x1080, motion blur
intro: { length: 12.2s, fps: 50, room: unchanged, sound: none }
small-move: { beside the speaker, logo: 150px, length: 1.15s, lands at: 6.2s }
name-card: { white, opens: 0.5s, leaves at: 9.55s }
subtitles: { size: 43px, bar: dark, words brighten as they are said }
outro: { length: 5.6s, fps: 60, words: name, tagline, web address }

# the outro
colour:
  brand: "#0B5CFF"          # swap for your brand colour, the background is made from it
  background: "#010610"
  words: "#FFFFFF"
metal: { colour: dark steel, brushed: sideways, roughness: 0.25, edges: small bevel }
engraving: { depth: 6% of the half width, floor: smoother and lighter }
light: { one strip, 0.5 x 7 plate units, passes: 2 }
spin: { turns: 1, 0.78s to 1.72s }
colour-change: { 0.6s, soft edge, follows the light }
logo: { size: 200px }
name: { slides out from behind the logo: 0.86s, size: 176px, then a light pass }
lines: { rise: 0.6s, gap: 0.25s }
sound: { long sweep, air, soft thud, soft slide, music: none }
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
