# Paprika Stipple video style

A warm, grainy cartoon that shows what goes on inside a head. The character is built from flat shapes with no outline, shaded only with dots. Loose dabs of paint fly around him and act out the idea: they circle, lock into a record, get swallowed, light up.

## At a glance

| | |
|---|---|
| **Good for** | Explaining something you cannot film: feelings, habits, memory, attention, decisions, health. Videos of 2 to 6 minutes. |
| **Not good for** | App demos, screen tours and videos full of numbers. |
| **Best audience** | Curious general audiences, students, and customers who need an idea explained gently. |
| **Pros** | Feels handmade and human. Everything is drawn in code, so no drawing skill, image tool or footage is needed. |
| **Cons** | Character scenes take time to pose well, and it has room for only a few words on screen. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/paprika-stipple
```

Then open and look at every image in `styles/paprika-stipple/reference/` and pull a few frames from `styles/paprika-stipple/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/paprika-stipple/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write what the character does and what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the drawings timed to it, and music or sound effects only if I want them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Character, scenes and words | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice (optional) | **ElevenLabs**. Pick a voice that is friendly and calm, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | A public-domain (CC0) track | Leave it out |
| Assembly | ffmpeg, and the font Jost (in `kit/`) | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | An idea for the character, a brand colour, a logo for the end card |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the character should be, and suggest three.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Tolly, a caramel hare with a song stuck in his head. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse Tolly and the Pocket Why series.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, drawn 12 times a second and played at 24.
- **Shapes.** Flat colour with slightly rough, printed-looking edges. No outlines. Ink is only for eyes, mouth and a few creases.
- **Shading.** Dots in a darker colour, denser towards one lower corner, always the same side.
- **Stages.** Cream or pink for real life. Black, then red, for inside the head. Maroon for falling.
- **Dabs.** Six or so loose strokes of paint. They are long and thin while fast, short when slow. The same dabs stand for the same idea all the way through.
- **Props.** One is enough.
- **Colours.** Cream paper `#EDE1C8`: real-life scenes, lettering. Paprika `#DE4313`: the jumper, the loudest dabs. Mustard `#F9B81F`: boots, the radio, dabs. Olive `#7C7430`: trousers, swatches, dabs. Lime `#C3BA66`: rings, plants, dabs. Caramel `#E08B4C`: Tolly's fur. Stage red `#8E1405`: inside the head, part two. Maroon `#7E1A06`: the fall, the end card. Black `#0B0705`: inside the head, part one. Pink `#EFCDB8`: walls. Ink `#150B08`: eyes, mouth, a few short lines.

### On-screen type (set in code)

- **Label on a swatch:** Jost Bold, capitals, 47 to 62 px. Two to eight words, cream on a dark swatch or dark on a light one.
- **Title on the end card:** Jost ExtraBold, capitals, about 172 px. Cream, letters pop on one by one, 0.055 s apart.
- **Swatch behind a label:** Drawn in code, about 110 px tall. Uneven edge, darker dots at one end, tilted 1 to 3 degrees.

## Shot types

1. **The feeling.** Character close up on plain cream. The dabs show what they are thinking about.
2. **Inside the head.** A see-through profile on black, with the idea laid out beside it.
3. **A detail in real life.** Legs, a hand or an object, on a flat pink wall.
4. **The plunge.** The whole body, small, tumbling through rings that repeat.
5. **The idea as an object.** One chunky prop acts out the idea while the character watches.
6. **The crowd.** A grid of small portraits shows a number without a chart.

## Motion and pacing

- **Thoughts fly round the head.** Enter: six dabs sweep in from outside the frame in about 0.8 s, thin and long while they are fast. Settle: they shrink to short beans and keep circling slowly, some behind the character and some in front. Acting: eyes follow a dab, then a hand goes to the chin and one ear folds. Exit: in this loop, maroon blobs cover the frame in about 0.4 s. The full film cuts instead.
- **Pieces lock into a record.** Enter: the profile grows in over 0.5 s, with a round window where the thinking happens. Spin: five dabs whirl inside the head and slow down. Lock: each one stretches into a wedge, and together they make a spinning record, about 1.9 s after the start. Loop: three wedges and three balls light up in turn, 0.34 s each, and never reach the empty fourth.
- **A number made of faces.** Enter: ten portraits pop on 0.055 s apart, each a little too big first. Beat: nine of them nod together, about 90 beats a minute. Notes: a small music note lands on each of the nine, 0.07 s apart. Joke: the black cat has no note. It looks left, then right.
- **From the boots up to the face.** Walk: two steps every 1.34 s, and the foot on the ground never slides. Camera: tilts up and pulls back in 0.9 s. Follow-through: ears swing a moment behind the head. Turn: a short dip and one closed-eye drawing hide the turn of the head.
- **The fall that repeats.** Rings: the same ring comes at you again and again, each one 1.9 times the size of the next. Body: a new tumbling pose about every 0.9 s, with arms and legs going different ways. Dabs: nine dabs race round the body. Exit: the character shrinks into black in 0.8 s.
- **A machine that repeats itself.** Stage: red blobs flood the black in about 0.5 s. Prop: the radio hops in from the right in two bounces, about 0.7 s, and squashes when it lands. Swallow: three balls drop in 0.42 s apart, and the radio squashes each time. Spit: they shoot back out of the radio 0.22 s apart. Arms fly up, then the ears droop.

## Sound

- **Voice (optional):** friendly and calm. It leads, and the pictures follow its words.
- **Music (optional):** light, at a walking pace (about 76 beats a minute), well under the voice.
- **Sound effects (optional):** soft swishes on the paint, optional.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what the character does. Give each scene one idea the viewer can see. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Design my character with the kit's drawing code: front, side and four expressions. Use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat.
4. **Stills.** Draw one finished still per shot with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/`. Time each action to its word.
8. **Render** each scene (see `kit/README.md`), then join them with ffmpeg and add the sound.
9. **Check** a frame every half second: no clipped limbs, nothing crossing the words, the character the same in every scene.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give one character the problem, and let us see it on their face first.
- Do let the dabs do a job: circle, build something, get swallowed, light up.
- Do keep the same three or four dabs or balls for the same idea all the way through.
- Do shade with dots in a darker colour, always from the same side.
- Do change the stage colour when you go from real life to inside the head.
- Do let ears, hair and sleeves arrive a moment after the body.
- Don't use outlines around everything. Ink is only for eyes, mouths and a few creases.
- Don't use smooth gradients or blurry shadows on the characters.
- Don't let the words or the swatches shake.
- Don't fill the stage with props. One prop is enough.
- Don't write full sentences on screen. The voice does that.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Paprika Stipple
format: 16:9, drawn 12 times a second, played at 24
character:
  build: flat shapes, no outline, ink only for eyes, mouth and creases
  shading: dots in a darker colour, denser towards one lower corner
  edges: slightly rough, as if printed
  same colours in every scene; plain cream only for the see-through head
palette: { paprika: "#DE4313", mustard: "#F9B81F", olive: "#7C7430", lime: "#C3BA66", caramel: "#E08B4C", ink: "#150B08" }
stage:
  real life: cream "#EDE1C8" or pink "#EFCDB8"
  inside the head: black "#0B0705" with specks, then red "#8E1405"
  falling, end card: maroon, dark on the left to "#8F2106"
type:   # free, Google Fonts
  labels: Jost 700, capitals, 47-62px, on a brush swatch, tilt 1-3deg
  title: Jost 800, capitals, 172px
motion:
  dabs-in: { count: 6, time: 0.8s, long and thin while fast, short when slow }
  swatch: { time: 0.65s, paint first, then words from the left }
  pop: { time: 0.3s, small overshoot, gap: 0.055s in a grid }
  lock-in-place: { spin: 1s, change shape: 0.5s }
  walk: { two steps: 1.34s, no sliding feet }
  camera-tilt: { time: 0.9s, eased both ends }
  follow-through: { ears and sleeves: 0.17-0.33s late }
  scene-change: paint blobs over the frame 0.4-0.5s, a fall into black, or a cut
pacing: { scene: ~8s, label: 1 per idea }
sound:
  voice: leads
  music: light, ~76 bpm, well under the voice
  sfx: soft swishes on the paint, optional
  master: { loudness: -16 to -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/paprika-stipple/) again and compare: every move in your video matches its clip there.
- No outlines round shapes and no smooth gradients on the character.
- The dots are always on the same side.
- The stage colour changes between real life and inside the head.
- Ears, hair and sleeves arrive a moment after the body.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end.
