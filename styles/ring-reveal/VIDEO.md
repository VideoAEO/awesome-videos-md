# Ring Reveal speaker intro and outro

The speaker starts in their normal room. A glowing ring opens from behind them and turns the room into the brand colour. The message then builds up around them while they talk: a wall of cards, a name tile, a page that turns into a video. The outro uses the same ring and ends on the logo.

This style makes two short files: an **intro** (12.2 s) and an **outro** (9.4 s). It is not a whole video.

## At a glance

| | |
|---|---|
| **Good for** | YouTube videos, courses and podcasts where the viewer sees your face. |
| **Not good for** | Channels with no face on screen, or footage where the camera moves. |
| **Best audience** | Anyone who watches your videos, on YouTube, your website or social. |
| **Pros** | Shows your face, your name and what you do in the first seconds. Works in any room, with no green screen. |
| **Cons** | You need a clean clip of yourself. The cut-out step takes several minutes. |

You are making a speaker intro and outro in this style, with my footage and my brand. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** If this style's folder is not already on this machine, download only this folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/ring-reveal
```

Then watch `styles/ring-reveal/examples/intro.mp4` and `outro.mp4` frame by frame, and look at every picture in `examples/keyframes/`. If you cannot download the folder, say so plainly before going on.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/ring-reveal/** Where the page and this file differ, follow the page. If you cannot open web pages, say so, then work from this folder.

The job has six stages. Do not skip one or merge two.

1. **Ask for what you need.** In one message, ask me for: a clip of me talking (see "Footage"), my name, my brand name, my logo (an SVG if I have one), my main colour, my web address, a tagline and font if I have them, what my viewers want, and whether I want my own voice or subtitles only. If I gave you a link, take the logo, colours and font from the site, show me what you found and ask if it is right.
2. **Write the script.** Follow "Script". Show me the intro and outro lines and the 15 card names. Wait for my yes.
3. **Prepare the footage.** Put everything into `kit/brand.js`, then run `python3 prep.py my-clip.mp4` inside `kit/`. Look at ten of the cut-outs in `work/cut/` on a plain colour. Fix lost parts, such as a microphone, as the top of `prep.py` says.
4. **Show me the pictures.** Make the six key frames below with my footage, on one sheet: `python3 film.py still intro 1.74,3.3,6.9,10.7`, then the same with `outro 3.8,9.2`. This costs nothing extra.
5. **Wait for my yes on the pictures.** Ask what to change. Do not film until I approve them.
6. **Film it.** Run `python3 film.py intro`, then `python3 film.py outro`. The clips land in `kit/out/`. Check them as "Checks" describes and hand me both.

## Recommended tools

| Job | Tool | Free or paid |
|-----|------|--------------|
| The agent | **Claude** (Claude Code) | Paid, required |
| Cutting the speaker out | Robust Video Matting, run by `kit/prep.py` | Free, required |
| Drawing every frame | A web page filmed in headless Chrome with Playwright, starting from `kit/` | Free, required |
| Joining the frames | ffmpeg | Free, required |

No image, video or voice model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** intro and outro videos.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Intro and Outro videos | A clip of the speaker, their name, one logo, the brand name, one brand colour, the web address | Tagline, brand font |

**Does not make:** whole videos. For those, suggest another style from `styles/index.md`.

## Footage

- One person, talking to a camera that does not move. Nobody else in the picture. 1920x1080 or larger, and 16:9.
- 25 to 35 seconds. The intro uses about 14 seconds of it and the outro about 10.
- Head and shoulders, close to the middle, with a little space above the hair.
- Hands may move. A plain room is fine. No green screen is needed.
- A clip made with an avatar tool works too, if it is an avatar of the speaker and they agreed to it.

**Never cut inside a clip.** Each clip uses one unbroken stretch of footage, from the first frame to the last. In `kit/brand.js`, `clip` pairs a second in the finished file with a second in the footage. Between two pairs the speed is even.

- **Subtitles only:** find the silent pauses in the footage (`ffmpeg -i my-clip.mp4 -af silencedetect=-35dB:0.2 -f null -`). Pick a stretch where the talking roughly fits the script. Run a silent pause up to about 2.5 times faster to close the gap. Leave the talking at normal speed.
- **With my voice:** play the footage at normal speed all the way. Move the subtitles and the timings in `kit/scene.js` to fit my words. Then add the sound of the same stretch with ffmpeg.

## Script

Keep it short and plain. Our example, with its timings:

**Intro**

| When | Words |
|---|---|
| 0.1 to 1.65 s | I’m going to do the intro now. |
| 2.35 to 3.4 s | You’re the expert. |
| 3.5 to 5.4 s | So why aren’t you on YouTube? |
| 5.95 to 7.35 s | I’m Andy from VideoAEO. |
| 7.65 to 9.75 s | We turn what you’ve already written |
| 10.05 to 11.9 s | into YouTube videos, done for you. |

**Outro**

| When | Words |
|---|---|
| 0.08 to 0.98 s | Thanks for watching. |
| 1.25 to 2.95 s | Got a blog post you’re proud of? |
| 3.2 to 5.45 s | We’ll turn it into your next video. |
| 5.95 to 7.7 s | See you in the next one. |

The pattern for the intro: a plain opening line, something true about the viewer, the question it leads to, who I am, what I do for them. The outro: thanks, one question, one offer, goodbye. Write new words for my business. Do not reuse ours, and do not invent results or numbers.

The graphics follow the words, so change them together: `cards` (what my viewers already have), `empty` (what they are missing), `page` (the thing that gets turned into something better), `steps` (the work I take off them) and `made` (what they end up with).

## Look

- **Room.** The speaker's own room, blurred a little and repainted from near-black to the brand colour. `prep.py` makes it.
- **Light part.** A pale background with a soft glow of the brand colour in one corner.
- **Layers.** Room, then cards, then the speaker, then subtitles. The speaker always covers the graphics behind them.
- **Shapes.** Rounded corners, soft shadows, no outlines except on the video player.
- **Colours.** Brand blue `#0B5CFF`: the ring, the tile and the room. Use your colour here. Night blue `#0C1020`: words, subtitle bar and the video player. Pale blue `#F2F5FD`: the light background. White `#FFFFFF`: cards and pages. Video red `#FF2B3D`: only the progress bar of a video. Link blue `#0A45CC`: the web address.
- **Words are set in code,** in my font. Never let an image model draw a word.

### On-screen type

- **Speaker name:** Bricolage Grotesque, weight 700, 112 px. Dark on light, letters set close. It rises into place.
- **Brand name:** Bricolage Grotesque, weight 700, 108 px. Dark on light. It slides out from behind the logo.
- **Tagline:** Bricolage Grotesque, weight 500, 41 px. One line. Leave it out if you have none.
- **Subtitles:** Hanken Grotesk, weight 600, 43 px. White on a dark bar. Each word brightens as it is said.
- **Web address:** Hanken Grotesk, weight 600, 42 px. A darker shade of the brand colour.

Long names get smaller by themselves so they stay inside the picture.

## Key frames

1. **The ring** (intro, 1.74 s). A glowing ring opens from behind the speaker. Inside it, the same room is in the brand colour.
2. **What you already have** (intro, 3.3 s). A wall of cards names the things the viewer has written. The speaker stays in front.
3. **Who is talking** (intro, 6.9 s). A rounded tile in the brand colour sits behind the speaker, with name and company beside it.
4. **What you get** (intro, 10.7 s). The page has turned into a video, and the work is ticked off below it.
5. **The pile** (outro, 3.8 s). The cards leave the wall and stack up beside the speaker.
6. **The end card** (outro, 9.2 s). Speaker on the left. Logo, tagline and web address on the right.

## Motion

- 50 frames a second. The footage runs at 25, so each of its frames is shown twice.
- **The ring** (intro, from 0.9 s). Start: 1.4 s in, as the first line ends. Open: it covers the whole picture in 0.78 s, slow, fast, slow. Speaker: stays in front of it and keeps talking. The footage is never cut.
- **Screen to tile** (intro, from 5.0 s). Screen: the empty video player slides behind the speaker in 0.85 s. Shape: it becomes a rounded tile in the brand colour. Light: a pale background opens from the same spot.
- **Page to video** (intro, from 7.3 s). Highlight: the lines of the page fill with colour, 0.1 s apart. Fly: each line flies into the video's progress bar. Steps: three labels tick themselves off.
- **Cards to video** (outro, from 2.8 s). Fly: 15 cards leave the wall, 0.07 s apart, 0.72 s each. Stack: they land on one pile, a little crooked, then square up. Turn: the pile becomes a video that starts to play.

## Sound

- None. Both example files are silent. If I ask for my own voice, see "Footage".

## Do's and don'ts

- Do use one unbroken stretch of footage in each clip.
- Do keep the speaker in front of everything that moves.
- Do line up each subtitle with the moment the mouth is moving.
- Do say who you are and what you do within the first seven seconds of the file.
- Do keep the finished end card on screen for about two seconds.
- Don't jump from one part of the footage to another. The face jumps too, and everyone sees it.
- Don't use footage where the camera moves.
- Don't let any word shake or drift.
- Don't put a promise or a number in the script that you cannot back up.

## Style values

```yaml
style: Ring Reveal
format: 16:9, 1920x1080, 50 fps
intro: { length: 12.2s }
outro: { length: 9.4s }
footage: { people: 1, camera: still, cuts: none }
colour:
  brand: "#0B5CFF"      # swap for your brand colour, the room follows it
  dark: "#0C1020"
  light: "#F2F5FD"
  link: "#0A45CC"
ring: { starts: 1.4s in the intro and 0.95s in the outro, opens: 0.78s }
cards: { count: 15, gap: 0.07s, fly: 0.72s }
tile: { size: 840px, corner: 210px, move: 0.85s }
subtitles: { size: 43px, bar: dark, words brighten as they are said }
sound: none
```

## Checks

- Step through each clip: the face never jumps, and most of all not where the ring opens.
- The mouth moves while a subtitle is brightening, and rests between lines.
- No bits of the old room around the hair, hands or microphone, on the dark part and on the light part.
- My name, brand name, tagline and address are spelled exactly as I gave them, and nothing is cut off.
- The logo matches my file. No VideoAEO logo, name, face or words are left anywhere.
- Both files play from start to end.

## Reference images

| File | What it is |
|---|---|
| `examples/intro.mp4`, `examples/outro.mp4` | Our own example at full quality |
| `examples/preview.mp4` | The two joined, for a quick look. The Intro and Outro label in the corner is only for this preview: never put it in my clips |
| `examples/keyframes/` | Six frames, in order |
| `kit/` | The code that made it |
