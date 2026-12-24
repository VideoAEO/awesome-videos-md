# Prism Caret video style

It starts with a blinking cursor on an empty, pale grey stage. The cursor flashes through four bright colours, types a short line, then turns into the whole film: an ask box swung past a very wide lens with a rainbow running round its edge, flat words that become solid blue letters, a screen that goes black and shows its glowing outlines before it fills in, a planet of dots that opens into a tunnel of light, and pictures racing behind one line that never moves.

## At a glance

| | |
|---|---|
| **Good for** | Launches and feature round-ups for AI, search and software products, 20 to 90 seconds. |
| **Not good for** | Testimonials, long tutorials, products you hold in your hand, warm or handmade brands. |
| **Best audience** | People who use software every day: on a launch post, YouTube, a home page or an event screen. |
| **Pros** | Very readable and very lively. Made fully in code with free tools, so any word can be changed late. |
| **Cons** | Lots of different scenes, so it takes more building than a one-idea style. The picture race flashes, so keep it short. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/prism-caret
```

Then open and look at every image in `styles/prism-caret/reference/` and pull a few frames from `styles/prism-caret/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/prism-caret/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Every scene | Web pages drawn in code and filmed frame by frame in Google Chrome (`kit/`) | Required, free |
| Solid 3D letters | three.js and opentype.js, both in `kit/lib/` | Required, free |
| Pictures for the race | Your own photos, eight or so | `kit/skies.py` paints them with NumPy |
| Your product screens | Your own screenshots, 2000 px wide or more | Simple made-up screens drawn in code |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, or record the script yourself |
| Assembly | ffmpeg, the Figtree font | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), 2 to 4 screenshots (2000 px wide or more) | Up to four brand colours, 6 to 8 photos for the picture race |
| Product demo | Product name, a logo, 4 to 8 screenshots or a screen recording of each step (2000 px wide or more) | The exact question or command to type on screen |
| Explainer | The text or link it is based on | A logo, screenshots |
| Social short | One line to land and a logo | One screenshot |

**General vibe (no screenshots):** fine for explainers and social shorts. Draw simple made-up screens in the style. Never pass a made-up screen off as my product.

**Does not make:** testimonial, thought leadership. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up night-sky guide called "Skywick". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (31 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments halfway through a move | The target for blur, glow and angle mid-move |
| `kit/` | The code for every scene | Start from this code. Change the words, colours and screens; keep the timing and the light |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product and my words, not our night sky.

## Look

- **Stage.** Pale grey `#F1F1F1`, a touch lighter in the middle and darker in the corners. Screens and boxes are pure white on top of it.
- **Type.** Black `#0B0B0D`, short lines, centred, lots of empty space.
- **Four lights.** Blue `#2A66FF` leads, then coral `#FF5A52`, amber `#FFB21A` and mint `#14B88A`. They appear as light only: a glow behind the cursor, a soft edge running round a box, a blur that clears into a picture. Swap them for my brand colours, with one in charge.
- **Bloom.** At its brightest a light has a near-white core and a wide, soft halo. It settles to flat colour in a quarter of a second.
- **Wide lens.** Flat boxes are seen from very close at a steep angle, so one end is three or four times bigger than the other.
- **Solid letters.** Lead blue, thick, lit from above, darker blue on the sides.
- **Dark view.** Pure black. Only thin glowing outlines, dim small text and light travelling along the edges.
- **Dots.** Round, on a strict grid that bends round a globe. Letters are five dots wide and seven tall.

### On-screen type (set in code)

- **Font:** Figtree (free, Google Fonts).
- **Main line:** SemiBold, about 117 px on a 1920 px wide frame, tracking -0.022 em, two to four words.
- **Over pictures:** SemiBold, about 144 px, white, soft shadow, perfectly still.
- **Typing:** each letter arrives blue with a blue glow behind it and cools to black in half a second.

## Motion and pacing

- **Cursor:** blinks for about 1.2 seconds, splits into four lights that bounce, gathers into one and types about 24 letters a second. The line deletes itself and the cursor turns on its side to become the next box.
- **Ask box:** swings from flat to a 45 to 50 degree angle in 0.4 seconds, then drifts. The rainbow runs once round the edge in 0.7 seconds. It pulls back in 0.7 seconds and lands on a phone.
- **Dial:** letters roll in 0.03 seconds apart and the line holds for half a second. The dial turns for about 1.6 seconds and each letter lifts off the line, turns blue and joins a ring in orbit.
- **Lights off:** white to black in 0.15 seconds on a click. Outlined layers draw in, spread apart in 0.6 seconds, close up, then a white flash.
- **Page fill:** headline types, text appears word by word in blue, and a soft four-colour block clears into a picture in 0.7 seconds while the camera pulls back.
- **Dots:** the planet pops in 0.35 seconds, turns at about 60 degrees a second, the camera dives through it in 0.25 seconds and the tunnel speeds up for 1.5 seconds.
- **Picture race:** the line swells through the colours in a second, then holds still. Pictures cut behind it from 0.4 seconds down to 0.1 seconds, about two and a half seconds in all, and the last one holds. Keep bright pictures in the slow part and use only dark ones for the quick cuts. For a wide audience, keep to about three cuts a second, for people with photosensitive epilepsy.
- **Joins:** one thing turns into the next. Use a plain cut only from pictures back to the stage.
- **Motion blur:** 180-degree shutter on everything fast.
- **Length:** 20 to 90 seconds.

## Sound

Music only in our example. No sound effects.

- **Music:** quiet and drum-free under the cursor, then the full beat as the ask box arrives. Use `sounds/music.ogg` unless I ask for a new one.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take, ElevenLabs public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, default settings, normal speed, with the music about 14 dB quieter than it.
- **Mix:** about -14 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Lines.** Write the short on-screen lines, the one question that gets typed, and the answer that fills the page. Say what each line turns into next. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
3. **Stills.** Render one clear frame per scene with `python3 cap.py <scene> stills 40`, with my words and colours.
4. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Edit the scenes.** Each scene is one page with its timings at the top. Keep cuts on the music: one beat is 0.714 seconds in the included track.
6. **Render** every scene in full (see `kit/README.md`).
7. **Join** the frames in order, add the music and a little grain so the pale stage does not show bands.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do let one small thing, the cursor, start everything.
- Do keep colour mostly as light: glows, edges and freshly typed letters.
- Do use a very wide lens on flat boxes, so one end looms.
- Do join scenes by turning one thing into the next: cursor to line, line to box, planet to dots.
- Do type every line. Let new letters cool from blue to black.
- Do give the eye a rest: hold a finished screen for a second or more.
- Don't fill backgrounds and boxes with the four colours. A little goes a long way.
- Don't fade whole lines in. They should be typed, rolled or swelled.
- Don't use more than four words in a big line.
- Don't show pictures for less than 0.1 s, or cut between very bright and very dark ones quickly. Fast flashing can harm people with photosensitive epilepsy.
- Don't put real small print on tilted screens. Nobody can read it.
- Don't copy the example's night-sky guide, words or name. Copy the look.

## Style values

```yaml
style: Prism Caret
format: 16:9 (1920x1080), 30 fps
colour:
  stage: "#F1F1F1"           # slightly darker corners
  paper: "#FFFFFF"
  ink: "#0B0B0D"
  lights: ["#2A66FF", "#FF5A52", "#FFB21A", "#14B88A"]   # blue leads; swap for the brand's
  dark: "#000000"
type:
  font: Figtree              # free, Google Fonts
  line: { weight: 600, size: 117px on a 1920px wide frame, tracking: -0.022em }
  words-per-line: 2-4
typing: { speed: 21-30 letters/s, new letter: blue, cools to ink: 0.5s, glow behind last 4 letters }
cursor: { flash: white core and wide glow, settles: 0.25s }
box:
  swing: 0.4s ease in-out    # very wide lens: CSS perspective about 430px on a 1280px stage
  angle: 45-50deg
  edge-light: four colours, once round in 0.7s, blur about 28px
letters-3d: { colour: lead blue, depth: about a quarter of the letter height, one letter at a time }
dark-view: { lights off: 0.15s, layers: 4, spread: 0.6s, flash back to white: 0.3s }
picture-block: { starts: soft four-colour blur, clears: 0.7s }
dots: { planet pops: 0.35s, turn: 60deg/s, dive: 0.25s, tunnel: 1.5s }
picture-race: { first: 0.4s, shortest: 0.1s, total: about 2.3s, then hold 0.6s, line: still, quick cuts: dark pictures only }
motion-blur: 180-degree shutter on every fast move
sound:
  music: quiet with no drums at first, full beat when the box arrives
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1.5dB }
voice: optional
```
