# Plush Leap video style

A fuzzy toy character has a small problem in a bright room, turns into beads, and lands in a blue sky full of giant phone screens. It explains the app by playing on it: hopping from button to button, running along a chart, diving through the glass. The mouth is felt shapes swapped by hand, the ears lag behind, and it all ends with a dance.

## At a glance

| | |
|---|---|
| **Good for** | App explainers, learning products, onboarding videos and friendly launches, 20 to 90 seconds. |
| **Not good for** | Serious topics, and products with no screen to jump on. |
| **Best audience** | New users and families, on YouTube, a landing page or an app store page. |
| **Pros** | Warm and easy to follow: the character shows how the app works by playing on it. Every tool except Claude is free. |
| **Cons** | 3D frames are slow to render (about two hours for 27 seconds on an ordinary computer), and the toy look sets a playful tone. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/plush-leap
```

Then open and look at every image in `styles/plush-leap/reference/` and pull a few frames from `styles/plush-leap/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/plush-leap/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D character, and this style depends on it) | Required |
| Character, phones, plants, room | **Blender** through its Python module (`pip install bpy`), starting from `kit/plush.py` and `kit/scenes.py` | Required, free |
| App screens, sky, title | One web page drawn in headless Chrome, starting from `kit/screens.html` | Required, free |
| Your product | Screenshots you send, redrawn with fewer, bigger parts | Made-up screens in the same style (general vibe only) |
| Music | `sounds/music.mp3`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**. Pick a bright, friendly voice that suits the character, with word timings | No voice, or record the script yourself |
| Assembly | ffmpeg, and the Nunito font in `kit/fonts/` | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The app or topic, and three to five things to show | A mascot drawing or character idea, 2 to 5 product screenshots (1000 px wide or more), brand colours, a logo |

**General vibe (no screenshots):** use made-up screens that carry one idea each. Never show made-up figures as if they were real ones about my product.

**Does not make:** testimonial, thought leadership, long tutorial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up plant-growing app called "Potterling" with a hare called Pim. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (27 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second through each move |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for the character and every scene | Start from this code. Change the character, the screens and the story; keep the timing and the way things land |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character, not Pim, and use my screens and my words. Never use another company's mascot.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, the giant phone already fits: keep it flat on and let the character run up it.
- **Character.** A stuffed toy. The head is nearly half the height, the legs are short, the hands are mittens. Short real fuzz all over, felt patches for the eyes, mouth and brows, fabric clothes with stitches. One feature that swings: ears, a tail, a scarf.
- **Room.** One bright, simple, toy-size room with a blue wall and soft light. It appears first and only briefly.
- **Sky world.** Deep blue at the top fading to white, with large faint white shapes, small blue ones and tiny sparkles that fit the topic. They drift when the camera moves.
- **Phones.** Giant, round-cornered, one flat case colour. Lying down like a floor, standing like a wall, or held in a hand.
- **Screens.** White, very few parts, thick shapes, one idea each. Redrawn, never a raw screenshot.
- **Props.** Felt too. They spring out of the screen where the character lands.
- **Colours.** Deep sky `#1F86DB`: top of the sky. Soft sky `#77BFF0`: middle of the sky, before it fades to white. Flat blue `#27B2F6`: the end shot, bars and buttons. Russet `#E2693A`: fur. Cream `#FFFAF0`: muzzle and white felt. Marigold `#FFB31A`: dungarees, and one highlight on a screen. Stripe navy `#2C4A8C`: sleeves. Coral `#FF6B57`: the phone case and the sticker. Grass `#35B872`: done buttons, plants, the green floor. Ink `#3A4250`: words on a screen.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **End title:** Nunito Black Italic, about 160 px. Capitals, white, one or two short words a line.
- **Name:** Nunito Black, about 54 px. Ink on a marigold pill.
- **Screen title:** Nunito Black, 64 to 96 px on a 780 px wide screen. Two to five words, ink.
- **Screen label:** Nunito Black, about 42 px on the same screen. One word under a picture.
- **Sticker:** Nunito Black Italic, about 150 px on the same screen. Coral letters, tilted 6 degrees.

## Shot types

1. **The real room.** A bright toy-size room where the problem starts. The character acts out the problem at a table, seen from two angles.
2. **The beads.** Open sky. A cloud of beads becomes the character.
3. **The giant screen, lying down.** A phone as big as a floor. The character lands on the buttons.
4. **The giant screen, flat on.** The app faces you, and the character runs across it like a game level.
5. **Big and small.** The big character talks beside a phone while a tiny one lands on it, gets a high five and dives in.
6. **The grid floor.** White and empty, until the last jump floods it with colour.
7. **The dance.** Flat blue, one title, one dance. Hold it as long as you like.

## Motion and pacing

- **Two speeds:** the character changes pose 15 times a second. The camera and the screens run at 30 whenever the camera moves.
- **The face does the talking.** Mouth: felt mouth shapes are swapped every 0.1 s, with no blend between them. Eyes: the eyes turn first and the head follows. Body: a sigh, a shrug, then a jump of surprise, each held for about half a second. Ears: they lag behind the head and swing past it before they settle.
- **Beads turn into the character.** Swirl: about 6,000 beads in the character’s own colours circle in the sky. Gather: they land in shape in about half a second, feet last. Pop: the beads switch to the plush toy with one squash, under 0.2 s. Fall: a look down, a gasp, then it drops out of the frame.
- **Hop from button to button.** Land: knees bend and the body squashes to 90% for two or three frames. Hop: 0.4 s in the air, one landing every 0.8 s. React: the button dips and fills with its colour, and a felt plant springs out. Camera: it starts close and tilted, then pulls back in one move as it works down the screen.
- **Run along the chart.** Step: one bar every 0.4 s, 0.27 s in the air. Fill: each bar dips, then fills with blue in about 0.2 s. Camera: it follows the run, then backs away. Finish: a cheer, a leap out of the screen, and the sticker pops.
- **One jump changes the world.** Bounce: three jumps, each higher than the last, 0.6 s apart. Ring: every landing sends a blue ring across the button. Flood: on the third the floor turns green in about half a second. Lift: a daisy shoots up in 0.6 s, goes a little too high and settles.
- **The dance at the end.** Loop: eight counts in 3.2 s, so it can repeat for as long as the voice needs. Pose: each count is one clear pose, and the knees dip in time. Order: lean left, lean right, kick, full turn, arms up. Title: two words pop in 0.2 s apart, then the name slides up.
- **Joins:** the character leaves one scene in the same direction it enters the next. Cut on the beat.
- **Pacing:** room shots of mostly 1 to 3 seconds, app takes of 2 to 8 seconds, then one long dance.

## Sound

Pick the music before you animate, and time every landing to it.

- **Voice (optional):** ask me at stage 1 whether I want one. The character speaks for itself, in the first person. One take for the whole script, then set the mouth shapes from the word timings.
- **Music:** cheerful, about 148 beats a minute (74 at half time). Use `sounds/music.mp3` unless I ask for a new one. With a voice, keep the music about 14 dB quieter than it.
- **Sound effects:** none by default. If I ask for them, keep them soft and on the landings only.
- **Mix:** -14 to -16 LUFS, true peak (the loudest instant) -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** One small problem, three to five things the app does, and an end line of two to four words. Beside each line write which screen the character is on and what it does to it. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Build it from `kit/plush.py`, then show me one sheet: front, side, five mouth shapes, one jump. Change it until I like it. This matters more than anything else.
3. **Beats.** Find the track's beat, list the scenes with their length in beats, and save it as `storyboard.md`.
4. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and say how long the render will take.
5. **Sheet.** Render one still per scene, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Draft.** Render every scene small with `--draft` and check the acting, the landings and the ears before any full frame.
7. **Render** every scene (see `kit/README.md`), then **join** with `assemble.py`.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do let the character touch everything it explains: land on it, run along it, dive into it.
- Do make the screen react to each landing, within two or three frames.
- Do give the character warm colours that stand out from the background.
- Do animate the character at 15 poses a second, and the camera at 30.
- Do start with a small, true problem in a real room.
- Do end a jump out of one scene with a landing in the next.
- Don't morph the mouth. Swap one felt shape for another.
- Don't add shiny plastic or skin. Everything on the character is fabric.
- Don't put more than five words in a screen title.
- Don't copy an app’s real screen as it is. Redraw it with fewer, bigger parts.
- Don't fill the sky. Faint shapes are enough.
- Don't copy Pim, the plants or the name. Copy the look.

## Style values

```yaml
style: Plush Leap
format: 16:9, 30 fps
colour:
  sky: ["#1F86DB", "#77BFF0", "#FFFFFF"]   # top to bottom, with faint white shapes
  flat-blue: "#27B2F6"
  character: { fur: "#E2693A", muzzle: "#FFFAF0", clothes: "#FFB31A", stripes: "#2C4A8C", boots: "#2FA866" }
  phone: "#FF6B57"
  screen: { paper: "#FFFFFF", ink: "#3A4250", done: "#35B872", line: "#E1E8F0" }
type:
  font: Nunito             # free, Google Fonts
  end-title: { weight: 900 italic, size: 160px at 1080p, case: capitals }
  screen-title: { weight: 900, size: 64-96px on a 780px screen, words: 2-5 }
  label: { weight: 900, size: 42px on a 780px screen }
character:
  build: big head (nearly half the height), short legs, mitten hands
  surface: short fuzz made of real hairs, felt patches for eyes and mouth
  poses-per-second: 15
  mouth: { swap every: 0.1s, blend: none }
  squash: { landing: 0.84-0.92, take-off: 1.05-1.14 }
  ears: spring, settle in about 0.5s
motion:
  gather: { beads: 6000, time: 0.5s }
  hop: { air: 0.27-0.4s, landing every: 0.4-0.8s }
  button-dip: { size: 93%, back in: 0.2s }
  floor-flood: 0.5s
  dance: { counts: 8, time: 3.24s, loop: yes }
camera: { smooth, always moving in the app world, starts close then pulls back }
pacing: { room shot: 1-3s, app take: 2-8s, end dance: up to 17s }
sound:
  music: { about 148 bpm, or 74 at half time, cheerful }
  sfx: none in our example
  master: { loudness: -14 to -16 LUFS, true-peak: -1.5dB }   # true peak = the loudest instant
voice: optional, the character's own
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/plush-leap/) again and compare: every move in your video matches its clip there.
- Every landing gets a reaction from the screen within three frames.
- The feet touch what they land on, and no hand or ear cuts through the head or the phone.
- The eyes look at what matters just before it happens.
- Every screen can be read at a glance, and no word is covered while it matters.
- The dance loops with no jump.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
