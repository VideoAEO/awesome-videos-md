# Thumbprint Slab video style

A clay explainer, filmed from straight above. Chunky characters lie on slabs full of thumb dents and act with swapped eyelids and mouths. Two rival groups of blobs, each in its own colour, crowd in, smear into a split screen and fight over the same seats. One big word is rolled from clay ropes. Once in a while it cuts to a dim, real-looking room for a dry joke. Everything moves at 12 drawings a second.

## At a glance

| | |
|---|---|
| **Good for** | Health, science, food and habits, or any idea with two sides fighting over one place. Videos from 30 seconds to 6 minutes. |
| **Not good for** | Showing a real product or app screen, charts with exact numbers, or a serious, formal brand. |
| **Best audience** | Curious viewers who like science told with a joke. |
| **Pros** | It looks handmade but needs no clay, camera or presenter. The characters stay the same in every scene, and the only paid tool you need is Claude. |
| **Cons** | Slow to render: about an hour for 30 seconds of film. Each new character takes some care to get right. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/thumbprint-slab
```

Then open and look at every image in `styles/thumbprint-slab/examples/keyframes/` and pull a few frames from `styles/thumbprint-slab/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/thumbprint-slab/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write which clay scene is on screen and what the character does in it. Name the two sides of the story and give each one a colour. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice, the scenes timed to it, and quiet music and small clay sounds only if I want them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code), on Opus 5.6 because it writes the 3D scenes | Required |
| Clay, slabs and the real room | **Blender**, run through Python, starting from `kit/` | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Music | A quiet public-domain track, such as `sounds/music.ogg` | Included |
| Assembly | ffmpeg, and the font in `kit/fonts/` | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and a source for every fact | A character idea, one colour for each side of the story, a logo |

**General vibe:** if I send only a topic, invent one main character and two groups of small creatures that stand for the two sides, and show me a still of each before the storyboard.

**Does not make:** product demo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style: a short story about coffee and sleep, with a sloth called Moss. "Yawnsley" is a made-up series.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (30 s, 16:9, soft music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the clay, the cast and every scene | Start from this code. Change the characters, colours and words; keep the light, the dents and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 30 seconds, so it is busier than a real video.

Copy the look, not the content: use my story and new characters, not Moss, the Dozers or the Jitters.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. For 9:16, keep the big face in the middle and put words above it.
- **Camera.** Straight down, no tilt and no horizon. The slab fills the frame.
- **Clay.** Rounded edges, soft dents, small lumps. No outline, no gradient. Only eyes, lips and wet things shine.
- **Light.** One soft light from the upper left, so every piece drops a soft shadow to the lower right.
- **Eyes.** White balls with a dark pupil. Clay lids cover them for sleepy, half shut for bored, gone for shocked.
- **Colours.** Powder blue `#7F98CB`: the slab behind the main character. Rose pink `#DE8BA4`: the slab for scenes inside the body. Night navy `#22357A`: the slab behind the big word. Sleepy teal `#35B7A8`: the Dozers, and their half of a split. Wired orange `#FF8420`: the Jitters, their half, and the big word. Mustard `#EFB321`: pyjamas and small signs. Sloth brown `#BC8A58`: moss's fur. Face cream `#F2DDB8`: moss's face, and most small words. Mug red `#E63A2E`: the mug, and nothing else.

### On-screen type

- **Big word:** Rolled clay ropes, about 460 px. One word, all capitals, once per film.
- **Names on a split:** Fredoka SemiBold, about 145 px. One name on each side, with a short line under it at about 87 px.
- **Line:** Fredoka SemiBold, 120 to 135 px. Three to five words, raised cream clay.
- **Closing line:** Fredoka SemiBold, about 165 px. Two short rows beside the character.
- **Small sign:** Fredoka SemiBold, 80 to 130 px. Brown on a mustard plaque.

## Shot types

1. **The big face.** One head fills the frame. All the acting is in the eyelids, eyes and mouth.
2. **The crowd.** Dozens of one creature packed edge to edge, all looking at the newcomer.
3. **The split.** Two colours meet on a slant. Each side has only eyes, a mouth and a name.
4. **The stage.** A few props in a row, with creatures jumping in and out.
5. **The big word.** Rope letters on a dark slab, with something heavy landing on them.
6. **The real room.** A dim bedroom with a wooden figure. The only shot that is not clay.

## Motion and pacing

- **Act with lids, then dive in.** Nod off: The head sinks over three quarters of a second and jerks back up in two drawings. Gulp: Mouth and cheeks swap shape for one drawing per gulp. Pop: The eyes jump a quarter bigger than normal, then settle in a third of a second. Dive: The camera falls into the open mouth in about half a second, each drawing about 1.6 times closer.
- **A crowd fills the slab.** Start: One character alone, then two or three more. Speed up: Each wave is about a quarter bigger than the last, so 1 becomes a full frame in about 1.6 seconds. Land: Each one drops tall, squashes flat, then springs back: three drawings. Bump: A newcomer lands on the first one, and every eye turns to look.
- **Smash into a split.** Wind up: Both lean back for two drawings. Smear: They stretch across the frame and become one twisted knot with dizzy eyes, four drawings in all. Split: The next drawing is two flat halves with a few flying crumbs. Name: Eyes open first, then the mouth, then one name every 0.7 seconds.
- **Steal the seat.** Settle: Sleepy ones hop in, squash the cushion and close their eyes. Streak: The rival comes in as a long flat smear, two drawings only. Knock: The sleeper is flung out, spinning, in a third of a second. Watch: The losers rise at the bottom edge and look up.
- **Cut to a real room.** Cut: No transition. Bright clay to a dim room in one frame. Turn: A wooden figure turns its head to the clock in small steps. Clock: The minute changes: 3:07 to 3:08. Quiet: Only the head, the clock and one slow sip move, so it lands as the dry joke.
- **A word that gets sat on.** Roll: Each letter is drawn on like a rope being laid, about a quarter of a second a stroke. Drip: Small drips stretch and pull back. Drop: A heavy character lands on a letter, and the letter drops by about a quarter. Rest: They get comfortable and fall asleep. The word stays readable.
- **Frame rate:** 12 new drawings a second, each held for two frames of a 24 fps video. Never add in-between frames or motion blur.
- **Cuts:** hard cuts only, about every 3 seconds. Hold a big face for up to 5.

## Sound

- **Voice:** calm and a little dry. It leads everything.
- **Sound effects (optional):** small real sounds of clay, pops and squeaks, one per move, quieter than the voice.
- **Music:** very quiet, about 15 dB under the voice.
- **Real room:** drop the music and let it go almost silent.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Two sides.** Say what the two sides are and what they fight over. Give each a colour and a mood.
2. **Script.** Two columns: what the narrator says, and the scene. Check every fact against a named source. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

3. **Cast.** Build the main character and both groups in `kit/cast.py`. Render one still of each.
4. **Shots.** Give every part one of the six shot types.
5. **Cost check.** The clay spends no credits. Tell me the cost of the voice, if I use one, and how long the render will take.
6. **Sheet.** One small test still per shot (`python scenes.py sip t 1 0,20,44`). Number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Voice.** Make or get the voice, and the time of every spoken word.
8. **Move test.** Render every third drawing small and look at them in a row. Check that each action reads: tall, flat, normal.
9. **Render** each scene at full size (`python scenes.py sip f`). It skips drawings that exist, so you can stop and go on later.
10. **Join** with `assemble.py`, then add the voice and music.
11. **Check** a frame every half second: no piece sinking into another, no clipped words, no word that moves.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick one main character and keep the face big. Lids and mouth do the acting.
- Do give each side of the story one colour and one mood, and keep them.
- Do work at 12 drawings a second and hold every drawing for two frames.
- Do leave thumb dents, small cracks and uneven edges on everything.
- Do keep the light coming from one side, so every piece drops a soft shadow.
- Do drop in one real-looking, almost still shot for a dry joke.
- Don't smooth the motion out. At 24 new drawings a second it stops looking like clay.
- Don't let words wobble with the clay. They land once and stay put.
- Don't use gradients, glows or glossy plastic. Only eyes and wet things shine.
- Don't put more than one big word in a short film.
- Don't show a floor or a horizon in the clay scenes. The slab is the whole world.
- Don't copy the example's story, characters or words. Copy the look.

## Style values

```yaml
style: Thumbprint Slab
format: 16:9, 24 fps, 12 new drawings a second
camera: straight down, no tilt (side view in the real room only)
light: one soft light from the upper left, soft shadow to the lower right
colour:
  slab: { main: "#7F98CB", inside: "#DE8BA4", night: "#22357A" }
  side-a: "#35B7A8"        # calm, sleepy, good
  side-b: "#FF8420"        # jumpy, rival
  accents: { sign: "#EFB321", words: "#F2DDB8", prop: "#E63A2E" }
type:
  font: Fredoka            # free, Google Fonts
  line: { weight: 600, size: 120-135px at 1080p, words: 3-5 }
  big-word: { made-of: clay ropes, height: 460px at 1080p, per-film: 1 }
motion:                     # 1 drawing = 1/12 s
  landing: [tall, flat, slightly tall], then rest
  smear: { stretch: 2 drawings, knot: 2 drawings }
  gulp: 1 drawing each
  eye-pop: { size: 1.25x, settle: 4 drawings }
  crowd: { growth: 1.27x per drawing, full: 1.6s }
  mouth-dive: { time: 0.5s, growth: 1.6x per drawing }
  split: { crumbs: 4 drawings }
  letters: { stroke: 3 drawings }
cuts: hard cuts only, about every 3s
real-room: { length: 3-4s, motion: head, clock and one slow sip }
sound: { voice: leads, music: 15 dB under the voice }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/thumbprint-slab/) again and compare: every move in your video matches its clip there.
- The main character looks the same in every scene.
- Each side keeps its own colour from start to end.
- Words stay completely still once they land.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every fact came from me or a named source.
- The final file plays from start to end with sound.
