# Lantern Cut video style

A shadow-puppet story told by one black paper character on a softly lit table. Thin knife cuts let the light through: fur, folds, stitches, eyes. The only colour comes from painted paper: tissue leaves, a sea made of strips, a sheet of kraft for the diagrams.

## At a glance

| | |
|---|---|
| **Good for** | History, nature, food and science told as a story. Calm explainers from 3 to 6 minutes. |
| **Not good for** | Software demos, fast adverts and anything with a lot of numbers. |
| **Best audience** | Curious viewers who like a well-told story. |
| **Pros** | One character carries the whole video, and it looks handmade. No image generator needed: everything is drawn in code. |
| **Cons** | Each new character has to be designed and jointed first, which takes time. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lantern-cut
```

Then open and look at every image in `styles/lantern-cut/reference/` and pull a few frames from `styles/lantern-cut/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lantern-cut/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Paper and paint textures | Ready-made in `kit/tex/`, or new ones from `kit/bake.py` (Python with NumPy) | Already included |
| Voice (optional) | **ElevenLabs**. Pick a voice that is calm storyteller, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | A public-domain (CC0) track | Leave it out |
| Assembly | ffmpeg, and the fonts Archivo and Patrick Hand SC (in `kit/`) | Free |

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

The folder holds our own example: Bram, a paper badger, finds out why leaves turn yellow. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (31 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse Bram and the Thornby Almanac.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second, with each puppet drawing held for two frames.
- **Table.** Warm lit paper, darker and pinker towards the edges. The lamp changes by less than 1% from drawing to drawing.
- **Puppets.** Flat black paper with thin tapered slits that let the light through. Never shaded, never outlined.
- **Joints.** Neck, shoulders, elbows, hips and knees all bend. Faces change by swapping the eyes and mouth in one drawing.
- **Depth.** In wide scenes, something blurred sits close to the lens.
- **Colour is for the subject.** Leaves, sea and kraft paper only.
- **Colours.** Lit paper `#F6E8E3`: the table under everything. Paper black `#17100E`: characters, branches, tools. Kraft `#C49A80`: diagrams and labels. Leaf green `#5E8A35`: painted tissue. Leaf yellow `#FFC62E`: the reveal, lantern light. Rust `#A8481A`: autumn leaves, second ink. Sea light `#5E90D7`: far water. Sea mid `#2E64B5`: middle strips, first ink. Sea dark `#163B7C`: nearest water.

### On-screen type (set in code)

- **Big word:** Archivo Bold, 330 px type, letters about 255 px tall. Capitals filled with loose leaves.
- **Diagram labels:** Patrick Hand SC, about 55 px. Spaced capitals on kraft scraps.
- **End card title:** Archivo Bold, about 130 px. Plain dark ink, two lines.
- **End card line:** Patrick Hand SC, about 55 px. Small capitals.

## Shot types

1. **Big face.** Head and shoulders on bare paper. All the acting is in the eyes and mouth.
2. **Deep landscape.** Sharp puppet in the middle, soft hills behind, and something blurred close to the lens.
3. **Busy table.** Heaps and strings of coloured paper around the black character.
4. **Painted sea.** Four torn strips of blue paper, sliding past each other.
5. **Word made of things.** One word, nothing else, filled with the subject of the video.
6. **Paper diagram.** A flat brown shape, two inks and small taped labels.

## Motion and pacing

- **The face changes in one step.** Swap, not blend: eyes and mouth are separate paper pieces. A new one replaces the old in a single drawing. Surprise: held 0.4 to 0.8 s before the grin. Reveal: the green tissue slips off at 2 s and the yellow leaf was there all along. Body: the head tips and settles a beat after the eyes.
- **Three depths, one table.** Middle: the character works in sharp focus, with a jointed arm that really holds the rake. Front: a blurred passer-by crosses close to the lens in about 2 s. Back: pale hills and trees stay soft and nearly still. Gag: the tree drops a new load on the tidy pile.
- **One small thing sets off a big one.** Build-up: a sniff, the head goes back, and a hold. Burst: the sneeze throws the top off the heap; pieces spin, fall and stay where they land. Colour: each basket is one colour, so the black character stands out. After: he freezes with wide eyes.
- **A sea made of strips.** Water: torn painted strips slide left and right at different speeds. Boat: sits between two strips, so the near one hides its bottom edge and it rocks with the swell. Leaf: drifts down, settles against the mast and turns into a sail. Light: a lantern adds the one warm spot in the blue.
- **A word built from scraps.** Arrival: scraps blow in from the right in one long gust and settle letter by letter, about 0.24 s apart. Smooth: this is the only move with a new drawing on every frame, 24 a second. Turn: from about 2.1 s the green scraps drop away, left to right, and leave yellow. Hold: the finished word stays still for about a second.
- **A diagram that draws itself.** First ink: blue water runs up the leaf, then its side veins grow. Second ink: red-brown sugar runs back the other way. Labels: appear with their line, already straight, and never move. Paw: the character reaches in to push a cork into the stem, lets go, and the last label appears.

## Sound

- **Voice (optional):** a calm storyteller. It leads, and the pictures follow its words.
- **Music (optional):** gentle, always there, about 12 dB under the voice.
- **Sound effects (optional):** soft and real (paper, water, footsteps), only if I ask.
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

- Do give the story one character and keep every notch and slit the same in each scene.
- Do cut the inside details as thin slits: fur, folds, stitches. They are what make black paper readable.
- Do save colour for the subject.
- Do hold each puppet drawing for two frames.
- Do put something blurred close to the lens in wide scenes.
- Do change expressions in one step, then hold.
- Don't shade or outline the puppets. They are flat black paper.
- Don't slide a stiff puppet across the frame. Bend a knee, turn the head, move a hand.
- Don't fade between scenes.
- Don't write captions over the puppets.
- Don't let labels or words shake.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Lantern Cut
format: 16:9
frame-rate: { video: 24fps, puppets: 12 drawings/s, word-of-scraps: 24 drawings/s }
table:
  paper: "#F6E8E3"
  edges: darker and pinker, soft
  lamp: tiny brightness change per drawing, under 1%
puppets:
  paper: "#17100E"
  slits: thin, tapered, lit paper shows through
  joints: neck, shoulders, elbows, hips, knees
  face: swap eyes and mouth in one drawing, hold 0.4-0.8s
colour:
  leaves: ["#5E8A35", "#FFC62E", "#E2661B", "#A8481A"]
  sea: ["#5E90D7", "#2E64B5", "#163B7C"]
  kraft: "#C49A80"
type:
  word: Archivo Bold capitals, filled with scraps, 330px
  label: Patrick Hand SC, 55px, spaced, on kraft scraps
motion:
  cuts: hard
  passer-by: blurred, crosses in 2s
  letters: scraps blown in from one side, about 0.24s apart
  scraps-fall: left to right, 1.3s
  sea: 4 strips, each at its own speed
  text: never shakes
pacing: { average shot: ~4.4s }
sound: { calm narrator, music about 12 dB under it, soft paper and water sounds, final mix about -14 LUFS for YouTube }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lantern-cut/) again and compare: every move in your video matches its clip there.
- The puppets are flat black, with every slit in the same place in each scene.
- Knees, elbows and necks bend. Nothing slides across the frame like a sticker.
- Scenes change with hard cuts.
- Colour is only on the subject.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end.
