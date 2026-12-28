# Moss Junction video style

A whole story told on a model railway. Tiny trains carry the subject past mossy trees and a little brick town, on a black stage with one teal light. White-table scenes and marker drawings explain the hard parts.

## At a glance

| | |
|---|---|
| **Good for** | Stories with a journey in them: how something is made, moved, paid for or changed over time. YouTube videos from 5 to 15 minutes. |
| **Not good for** | Software demos, fast promos, and anything needed today: the 3D takes hours to render. |
| **Best audience** | Curious viewers who like a story, and buyers who need a dry process made clear. |
| **Pros** | Charming and hard to forget. Free tools only, apart from the optional AI voice. |
| **Cons** | Slow to render without a graphics card. Needs a strong voice and script. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/moss-junction
```

Then open and look at every image in `styles/moss-junction/reference/` and pull a few frames from `styles/moss-junction/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/moss-junction/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note what the scene shows, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) on **Opus 5.6** | Required |
| Trains, trees, town and tables | **Blender**, run through Python (`pip install bpy`), starting from `kit/` | Required, free |
| Captions, cards and marker drawing | **Python** with Pillow, starting from `kit/ink.py` and `kit/compose.py` | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Your own voice |
| Fonts | Urbanist and Patrick Hand. Included in `kit/fonts/` | Already included |
| Music | A gentle public-domain (CC0) track. Ours is "Champ de tournesol" by Komiku, from OpenGameArt | Leave it out |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The subject, and the three to six stages it goes through | A logo, one chart's numbers with the source |
| Thought leadership | The idea in one sentence, and the story that proves it | A logo |

**General vibe (no product files):** an explainer or thought leadership video can use models only. Never show made-up results as if my product made them.

**Does not make:** promo, product demo, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up overnight parcel service called "Nettlepost". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (32 s, 16:9, music only) | Watch it first, start to end. A real video is slower |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six more moments, most caught halfway | The target for the focus pull, the turntable, the drawing and the night scene |
| `kit/` | The code for every model and scene | Start from this code. Change what the train carries, the signs, cards, words and colours. Keep the light, the focus and the speed |

Copy the look, not the content: use my subject and my words, not our parcel story.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second.
- **Stage.** Black, `#05090B`, with one soft teal glow, `#0B6E80`, on the cloth behind the models. The glow fades to black before the edges.
- **Greens.** Moss `#4E6325` and pine `#1F4A2B`. Foam-like leaves in clumps, dry grass tufts, loose stones by the track.
- **Trains.** Engine marigold `#D9962B` with copper and brass. Wagons teal `#2F7F7C`, brick red `#A8483A` and cream. If I have brand colours, use those on the engine and wagons.
- **Finish.** Matte paint, a little uneven, like a brush. Visible rivets, planks and couplings. Never glossy plastic.
- **Light.** One large warm light from the front left, one weaker cool light from the front right.
- **Lens.** Very shallow focus in close shots: one thing sharp, the rest soft. Nearly everything sharp in wide shots.
- **White table.** `#EEF1F3`, soft shadows, wooden peg people, small cards on easels.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fact caption:** Urbanist Bold Italic, 46 px at 1080p. White, bottom left, over a soft shadow.
- **Source number:** Urbanist Bold, 34 px at 1080p. White, in the corner. It matches a list in the description.
- **Printed cards:** Urbanist ExtraBold and Bold, about a fifth of the card's height for the main number. Dark ink on warm white card.
- **Handwriting:** Patrick Hand, drawn stroke by stroke, about 104 px at 1080p. Marker red words, marker blue arrows.
- **Closing line:** Urbanist Bold, 50 px at 1080p. White, on the black front board of the layout.

## Motion and pacing

Trains run slowly and evenly, and the camera stays still or slides slowly beside them. Focus does most of the work.

- **The town opens the story.** Place: Houses and one tall clock tower stand on the left. The right side stays open, so the train has somewhere to go. Train: Comes out from behind the houses and runs over the crossing at a steady speed. Camera: Slides slowly to the right, much slower than the train. Glow: One soft teal circle behind the town, black before it reaches the edges.
- **The train carries the story.** Camera: At the height of the engine, sliding along at nearly the same speed. Focus: Only the train is sharp. Trees in front and behind go soft. Speed: Close up, a train takes about 4 to 5 seconds to cross a still frame (measured). In a wide shot, about twice as long. Caption: The fact wipes in from left to right behind a soft blur, in about 1 second (measured).
- **A choice, seen from above.** Arrive: The engine rolls on to the turntable and slows to a stop. Turn: The table turns to the chosen track in about 1.3 seconds, slow at both ends. Leave: The engine pulls away, gently at first. Signs: One word for each track, flat to the camera.
- **A loop drawn by marker.** Blue first: Each arrow is drawn in about 0.6 seconds, arrow head last. Red follows: The words are written close behind, one letter after another. Objects: A parcel, an engine, a courier and a house mark the corners. Return: The last arrow comes back to the start, so the drawing becomes a loop.
- **A chart made of parcels.** Set down: Each piece drops from above in about 0.24 seconds, with one tiny bounce. Rhythm: A new piece about every 0.15 seconds, left to right. Compare: The middle pile grows much taller than the other two. Label: A small card on an easel gives each pile its time and number.
- **The chart arrives by train.** Start: Focus is on the people waiting. The train behind them is soft. Stop: The train slows for about 2.7 seconds until the card is in the middle. Pull focus: Focus moves from the people to the card in about 1 second, and the people go soft. Push in: The camera moves in a little while you read.
- **Cuts.** Hard cuts, with a soft fade now and then.
- **Pacing.** In a real video a shot lasts about 7 seconds. Cut to the white table every minute or two, when an idea needs explaining.

## Sound

- **Voice:** leads. One clear, close take for the whole script.
- **Music:** gentle, about 20 dB under the voice. Let it stop for a second or two when the story turns.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Pick the one thing that travels through the story. Beside each line, note the scene, what the train carries and what is sharp. Give every fact a source number. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Cost check.** The models cost nothing. If I want an AI voice, tell me the ElevenLabs cost first. Tell me how long the render will take: time three frames and multiply.
3. **Sheet.** Render one still per scene with `kit/scenes.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

4. **Voice.** Make or take in the voice and get the word timings.
5. **Build** the scenes from `kit/scenes.py`. Each one is a function of time, `F(t)`. Move the times to the word timings.
6. **Render** each scene. It skips finished frames, so it can be stopped and started again.
7. **Add** the captions with `kit/compose.py`, then join and mix with `kit/assemble.py`. Add the voice with ffmpeg.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick one thing that travels through the whole story, and put it on the train.
- Do keep the camera low, at the height of the driver.
- Do keep one thing sharp and let the rest blur.
- Do cut to the white table when an idea needs explaining.
- Do put numbers on things in the scene: a card, a sign, a pile.
- Do give every fact a small source number, and list the sources in the description.
- Don't fly the camera around. These are heavy little models on a table.
- Don't let trains speed up or stop suddenly.
- Don't float big titles over the models.
- Don't light the backdrop evenly. It needs one glow, and black around it.
- Don't copy the example's words, name or parcel story. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Moss Junction
format: 16:9, 25 fps
stage: { bg: "#05090B", glow: "#0B6E80", glow-shape: one soft circle behind the models, black by the edges }
models:
  greens: ["#4E6325", "#1F4A2B"]
  engine: "#D9962B"
  wagons: ["#2F7F7C", "#A8483A", "#CDBE93"]
  buildings: ["#A8483A", "#B27A2C", "#8E8B86"], roofs: ["#2E6B5E", "#45484E"]
  finish: matte paint, slightly uneven, like a brush
light: { key: large and warm from front left, fill: cool from front right, about a third as strong }
lens:
  side: { height: driver's eye, focus: very shallow, only the train sharp }
  top: { straight down, slow turn of about 6 degrees }
  town: { a little above the roofs, slow slide with the train, clock tower at one side }
  wide: { everything nearly sharp, black front board at the bottom }
white-table: { bg: "#EEF1F3", arrows: "#2C2FA8", words: "#CF2A2C" }
type:
  caption: { font: Urbanist 700 italic, size: 46px at 1080p, place: bottom left }
  source: { font: Urbanist 700, size: 34px at 1080p, place: corner }
  card: { font: Urbanist 700-800, ink: "#0E2228", card: "#F0EEE7" }
  hand: { font: Patrick Hand, drawn stroke by stroke }
motion:
  train: { steady, close up 4-5s to cross a still frame, wide about 9s }
  train-stop: { ease out, 2.7s }
  turntable: { 1.3s, ease in-out }
  focus-pull: { 1s, ease in-out }
  caption-wipe: { 1s, left to right, soft blurred edge }
  arrow: { 0.6s, head last }
  set-down: { 0.24s, one tiny bounce, gap: 0.15s }
  cuts: hard, with a soft fade now and then
pacing: { average shot: 7s, white table: every 1-2 minutes }
sound:
  voice: leads
  music: { gentle, ~20 dB under the voice, stops at turning points }
  sfx: none needed
  master: { loudness: -16 to -14 LUFS for YouTube, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/moss-junction/) again and compare: every move in your video matches its clip there.
- Wheels turn at the speed the train moves, and wagons stay coupled round every curve.
- In each close shot, the thing the voice names is the thing in focus.
- The backdrop falls to black before the edges of the frame.
- Every source number on screen is in the description.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
