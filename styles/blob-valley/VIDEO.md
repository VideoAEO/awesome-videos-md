# Blob Valley video style

Short lines hop into place on a near-white stage, one word in blue. Pale, lifelike valleys slide up behind clean white cards and frosted glass. A crowd of flat, one-colour characters with big white eyes lands on the words, stands on the cards and pours in from the top. Everything is cut on the beat of one bright track.

## At a glance

| | |
|---|---|
| **Good for** | Friendly product launches, feature round-ups and social promos, 20 seconds to three minutes. |
| **Not good for** | Serious topics, long tutorials and videos with a person talking. |
| **Best audience** | New users and buyers, on a launch page, YouTube, X or LinkedIn. |
| **Pros** | Warm and quick to follow. All the art is made in code with free tools, so the characters can match your brand. |
| **Cons** | The lines must be very short. The characters set a playful tone that does not suit every brand. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/blob-valley
```

Then open and look at every image in `styles/blob-valley/reference/` and pull a few frames from `styles/blob-valley/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/blob-valley/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D valleys, and this style depends on them) | Required |
| The valleys | **Blender** through its Python module (`pip install bpy`), starting from `kit/land.py` | Required, free |
| Characters, clouds, cards, words | One web page filmed frame by frame in headless Chrome, starting from `kit/film.html` | Required, free |
| The falling crowd | **Pymunk**, a physics library for Python (`kit/pile.py`) | Required, free |
| Your product | Screenshots you send, redrawn as small clean cards | Made-up cards in the same style (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg, the Inter font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), three jobs the product does, and 1 to 3 product screenshots (1600 px wide or more) | Brand colours, three to six objects from the business to turn into characters, one real number for the glass card |

**General vibe (no screenshots):** a promo without screens can use made-up cards that only carry words. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, explainer, thought leadership, testimonial, tutorial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up team of helpers for small shops called "Mossby". Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second through each move |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the word hop, the sign flip, the wheel, the rising valley, the card flip and the growing tile |
| `kit/` | The code for every scene | Start from this code. Change the words, the characters, the places and the cards; keep the timing and the way things land |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words, my product and characters from my business, not our mug, toast, shop sign and name.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, stack the cards and give the crowd the bottom third.
- **Stage.** Near-white `#F6F6F6` with a faint dot pattern that drifts slowly. Never a gradient.
- **Black.** One short black scene for the word wheel, to break up the white.
- **Valleys.** Pale lifelike places made in Blender: chalk rock, a soft blue sky, far hills in haze, turquoise water. Quiet enough that white cards and words are easy to read. Two different places in a short film. One large still each, with a slow push in.
- **Characters.** One flat shape in one colour, no outline, no shading. Two big white eyes, ink oval pupils, one small mouth, sometimes brows. Short legs only when they stand on something. Draw them from objects in my business.
- **Colours.** The bright colours belong to the characters: `#3A97F6`, `#FB5F52`, `#FFC31F`, `#37B876`, `#8A72EA`. Text and cards stay white, ink and one blue `#36A1F4`.
- **Cards.** Plain white, round corners, a soft shadow, a small label and one short line.
- **Glass card.** Frosted, tinted blue, with one small chart and one big number. White semi-bold text so it stays readable.
- **Clouds.** White and soft, on the white stage, with a character asleep in one or riding it.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts), Medium, letter spacing -0.022em.
- **Opening word:** about 335 px at 1080p, then shrinks to line size.
- **Line:** 90 to 125 px, two to six words, one word stays blue.
- **Word wheel:** about 138 px, white on black, a blue word fixed beside it.
- **Card text:** about 42 px, with a 30 px label above.
- **Big number:** SemiBold, about 126 px.

## Motion and pacing

- **Word hop:** each word jumps up about 30 px in 0.4 seconds, 0.12 to 0.2 seconds after the last. It arrives blue and turns to ink.
- **Opening:** one huge word, then it drops to line size in 0.36 seconds with a touch of blur.
- **Landing:** a character drops in on the beat, squashes about 30%, and shakes the line it lands beside.
- **Crowd:** one object changes on the beat (our shop sign flips from Closed to We're open in about a third of a second). Then about 27 characters drop from the top, one every 0.05 seconds, bounce, pile up, blink and look around. Use real physics, not hand-made paths.
- **Word wheel:** one step takes 0.34 seconds with motion blur, then rests for about 0.6 seconds. The fixed blue word gives a tiny nod at each stop.
- **Valley sheet:** the valley rises over the white stage with round corners, stops at 40%, waits, then fills the frame.
- **Cards:** spring in half a beat apart, like stairs. A cord draws itself from one to the next and a yellow dot runs along it. When the dot arrives, the card flips to a second example and its character jumps.
- **Glass card:** a small tile with a character inside grows into the full card in 0.55 seconds. Bars grow, the tallest lifts the character, and the number counts up in 1.5 seconds, slowing at the end.
- **Close:** the name with one character beside it, and five large characters peeking up from the bottom edge.
- **Rest:** things overshoot a little, then hold still long enough to read.
- **Joins:** hard cuts on the first beat of a bar. Never start a scene on an empty frame.
- **Pacing:** a new shot just under every 2 seconds in a long film, scenes of 4 to 7 seconds in a short one.

## Sound

One bright electronic track carries the film. Pick it before you animate anything.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Music:** 125 to 130 beats a minute. Use `sounds/music.ogg` (130) unless I ask for a new one. Find its beat first and time every scene in beats. Line the crowd up with the moment the track gets louder.
- **Sound effects:** none by default. If I ask for them, keep them soft and few, on the landings only.
- **Mix:** -14 to -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as five to seven lines of two to six words each: the problem, the change that brings the crowd in, a list of jobs for the wheel, a chain of three steps for the cards, a resting line for the cloud, one number, and the name. Mark the blue word in each. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Beats.** Find the track's beat. List the scenes with their length in beats, and save it as `storyboard.md`.
3. **Characters.** Draw five to eight shapes from my business and show them together.
4. **Valleys.** Render each place small first, fix the light and the haze, then render it at full size.
5. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
6. **Sheet.** Film one still per scene, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Crowd.** Run `pile.py` and watch the fall once at small size.
8. **Film** every frame with `shot.py` (see `kit/README.md`), then **join** with `assemble.py`.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick the music first and cut on its beats.
- Do keep one blue word per line. It is the word people should remember.
- Do give every character the same big white eyes, and let them look at what matters.
- Do keep the valleys pale and quiet, so white cards and words stay easy to read.
- Do let things overshoot a little, then hold still long enough to read.
- Do give characters a job in the scene: land on it, stand on it, sleep in it.
- Don't shade or outline the characters. They are flat shapes in one colour.
- Don't use the crayon colours for text or cards.
- Don't put a line longer than six words on screen.
- Don't fill the valley with detail behind the cards.
- Don't move the background fast. A slow push in is enough.
- Don't copy the example's characters, words, sign or name. Copy the look.

## Style values

```yaml
style: Blob Valley
format: 16:9, 30 fps
colour:
  stage: "#F6F6F6"        # with a faint, slow-moving dot pattern
  ink: "#1B1B1D"
  signal: "#36A1F4"       # one word per line
  black-stage: "#070708"
  valley: { sky: "#8DBCE1", chalk: "#DDDAD7", water: "#8AC7DF" }
  characters: ["#3A97F6", "#FB5F52", "#FFC31F", "#37B876", "#8A72EA"]
type:
  font: Inter             # free, Google Fonts
  opening-word: { weight: 500, size: 335px at 1080p }
  line: { weight: 500, size: 90-125px at 1080p, tracking: -0.022em, words: 2-6 }
  wheel: { weight: 500, size: 138px at 1080p, row: 186px }
  card: { label: 600 30px, text: 500 42px at 1080p }
  number: { weight: 600, size: 126px at 1080p }
motion:
  word-hop: { rise: 30px, time: 0.4s, gap: 0.12-0.2s, colour: blue to ink in 0.45s }
  opening-shrink: { time: 0.36s, ease: in-out }
  wheel-step: { time: 0.34s, ease: in-out, hold: 0.6s, blur: yes }
  sheet: { corners: 90px, first stop: 40% up, then full, 0.5s each }
  card-in: { spring, gap: half a beat }
  card-flip: { time: 0.42s, gap: half a beat }
  tile-to-glass: { time: 0.55s, blur behind: 33px }
  count-up: { time: 1.5s, ease: out }
  background: { slow push in, about 1.3% a second }
characters: { eyes: big and white, pupils: ink ovals, blink: every 2.7s, squash on landing: 30%, no outline, no shading }
pacing: { shot: just under 2s in a long film, scenes: 3.7-7.4s in a short one, cuts: on the beat }
sound:
  music: { about 128-130 bpm, bright electronic }
  sfx: none
  master: { loudness: -14 to -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/blob-valley/) again and compare: every move in your video matches its clip there.
- Every scene cut lands on the first beat of a bar.
- Every line has exactly one word that stays blue (titles over a valley are all white).
- Every line can be read before it leaves.
- No character covers a word, and no first frame of a scene is empty.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
