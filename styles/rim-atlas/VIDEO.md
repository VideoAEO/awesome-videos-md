# Rim Atlas video style

Every shot is the edge of a different world, seen very close: a planet at dawn, cracked glaze, moss, a slice of fruit, wool, chalk on slate, ink on paper. The edge is always the same curve in the same place, so hard cuts feel like one thing changing its skin. One soft serif word sits on the curve. The cuts speed up with the music, then the curve shrinks into a small glowing ring beside the product name.

## At a glance

| | |
|---|---|
| **Good for** | Launch teasers, new version announcements and event openers, 10 to 30 seconds. |
| **Not good for** | Tutorials, product demos, or anything that has to explain. |
| **Best audience** | A broad audience on a launch page, X, LinkedIn or an event screen. |
| **Pros** | Feels like an expensive film shoot with free tools: no image or video model. Easy to follow with the sound off. |
| **Cons** | Says very little: about three words and a name. Needs 15 or more different worlds. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/rim-atlas
```

Then open and look at every image in `styles/rim-atlas/reference/` and pull a few frames from `styles/rim-atlas/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/rim-atlas/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the one line and a list of worlds from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words and music (a voice only if I asked for one), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the 3D scenes, and this style depends on them) | Required |
| The 3D worlds | **Blender** through its Python module (`pip install bpy`), starting from `kit/plates3d.py` | Required, free |
| Flat worlds, the planet, the word, the cuts | **Python** with NumPy, SciPy, OpenCV and Pillow, starting from `kit/` | Required, free |
| Close-ups of your product | Photos you send, scaled and turned so their edge sits on the curve | Made-up worlds only |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice |
| Assembly | ffmpeg, the Source Serif 4 font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), one line of three to six words | 3 to 8 close-up photos of your product or materials (2000 px wide or more), brand colour |
| Thought leadership | The idea as one line of three to six words | A logo |
| Social short | One line of three to six words | A logo |

**General vibe (no screenshots):** every type works with made-up worlds alone.

**Does not make:** product demo, explainer, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up research notebook app called "Tarnfield". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (21 s, 16:9, with music) | Watch it first, start to end. Then flip between shots and see that the curve never moves |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six more worlds from the example | The target for texture, light and how the word sits |
| `kit/` | The code for every world and the cut | Start from this code. Change the worlds, the words and the name; keep the curve, the light and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: choose worlds that belong to my subject, and use my words.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, keep the top of the curve at the middle of the frame and make the radius 1.6 times the frame width.
- **The curve.** One arc for the whole film. Its top is centred, 51% of the way down. Its radius is 1.18 times the frame width, so it drops by about a fifth of the frame height at the sides. Bumps may break the outline, but the average line must not move.
- **Below the curve:** one world, filled edge to edge, shot as if through a macro lens. It needs a texture you can almost feel and one surprising detail.
- **Above the curve:** one plain ground. It can be black, a soft gradient, paper or a flat colour. Never a second subject.
- **Mix of worlds.** About half lifelike 3D (sand, moss, wax, wool, coral, glaze, crystal, lava, wing scales, tile), a quarter flat prints and drawings (woodcut, chalk, map, halftone, watercolour), the rest light and glass (planet, stained glass, record, fruit).
- **Neighbours differ.** Next to each other, two worlds must differ in at least two of: brightness, colour, scale, material.
- **Light.** For 3D worlds: one strong low light from the side, one weak coloured light opposite, a dim room. The near part of the ball falls slightly out of focus.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Source Serif 4 Regular (free, Google Fonts).
- **The word:** one at a time, 70 px at 720p, growing to about 124 px in the fastest part. Each letter is turned to follow the curve, and the lowest part of the word just clears it.
- **Its material:** worn ink on paper, broken chalk on slate, a small glow on dark crystal or lava, bleeding edges on wet paint, slightly soft where the picture is soft.
- **Depth:** in 3D worlds the word stands behind the subject, so tufts, seeds and points overlap it.
- **The name:** 84 px at 720p, straight, once, beside the ring.

## Motion and pacing

- **Cuts:** hard, on the beat. No fades, wipes or slides anywhere.
- **Roll:** in 3D worlds the ball turns about 0.6 degrees a second around its own centre. The ground behind stays still. Flat worlds do not roll.
- **Push:** every world moves in by 1.2% a second, centred on the top of the curve.
- **Speed-up:** 2.5 seconds, then 1.3, then 0.64, then 0.32, then 0.16 for the last second.
- **Words:** none for the first 5 seconds. Then each word stays for 6 to 9 worlds (the last one for up to 15) and swaps on a cut.
- **Close:** the planet returns and shrinks for 1.95 seconds, slow, fast, slow, until its glowing edge is a ring. The name fades in beside it from a soft blur over 0.8 seconds and holds for about 2.2. The ring then opens back onto the first shot in 1.6 seconds, so the film loops.
- **Safety:** when shots are shorter than 0.3 seconds, use only dark worlds. Fast light and dark flashes can harm people with photosensitive epilepsy.

## Sound

Music only. There are no sound effects, because the music already marks the cuts.

- **Music:** piano and strings, a few single notes at first, then a full lift. The lift lands on the first 0.32 second cut. Use `sounds/music.ogg`, which is already cut to this length, unless I ask for a new one.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one short take, with ElevenLabs voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, normal speed, music about 14 dB quieter than it.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the one line of three to six words, split into two to four beats of one or two words each, plus the name. Show it to me as text with a list of 15 to 25 worlds that belong to my subject, and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Order.** Put the worlds in an order where neighbours differ. Mark which are 3D, flat or from my photos. Save it as `storyboard.md` with the time of each cut, taken from the beats of the music.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and the render time: about two minutes for each 3D world on four processor cores.
4. **Drafts.** Render every world small (640 px wide, 24 samples, a few seconds each) and fix the weak ones. Drop any world that looks computer made.
5. **Sheet.** Number the stills with their words on, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** the worlds at full size with the kit (see `kit/README.md`), 10% larger than the frame so they can roll.
7. **Check the curve.** Lay all the worlds over each other at half strength. You should see one clean arc.
8. **Cut** with `film.py`. Change the CUTS list, the words and the name.
9. **Mix** with `assemble.py`.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put the curve in exactly the same place in every shot. Check it by flipping between two stills.
- Do make neighbours as different as you can: cold then warm, dark then pale, tiny then huge.
- Do give each world one detail worth a second look, such as a gold crack or a drop of dew.
- Do cut on the beat, and shorten the shots as the music builds.
- Do make the word belong: ink on paper, chalk on slate, light on dark.
- Do mix lifelike 3D with flat prints and drawings.
- Don't fade, wipe or slide between worlds. The matching curve does that job.
- Don't put a sentence on screen. One word at a time, two at most.
- Don't animate the word. It arrives with a cut.
- Don't flash between very dark and very bright shots in the fastest part. It is hard to watch and can be unsafe for some people.
- Don't add sound effects on the cuts. The music already marks them.
- Don't copy the example's words, name or order of worlds. Copy the look.

## Style values

```yaml
style: Rim Atlas
format: 16:9, 30 fps
rim:
  rule: one arc, same place in every shot, never moves on a cut
  top: 51% down the frame, centred
  radius: 1.18 x frame width      # drops 20% of the frame height by the sides
  below: one world, filled edge to edge
  above: one plain ground, 50% of the frame
colour:
  dawn: { hot: "#FFC58A", coral: "#FF7A5C", rose: "#CF4A72", air: "#3F739C", space: "#05070C" }
  grounds: ["#0B0B0D", "#0F3B3A", "#E9DCC3", "#F7C95C", "#1E1140", "#F2C6BD"]
  rule: next ground always differs in hue or brightness
  word: "#FFF3E6"                 # or the ink of that world
type:
  font: Source Serif 4            # free, Google Fonts
  word: { weight: 400, size: 70px growing to 124px at 720p, one word, bent along the rim, sits on it }
  name: { weight: 400, size: 84px at 720p, straight, once }
word-material: ink on paper, chalk on slate, light on dark, soft where the shot is soft
motion:
  roll: 3D worlds turn 0.6 degrees a second under a still rim and a still ground
  push: 1.2% a second in every world, centred on the top of the rim
  cut: hard, on the beat, no transitions
pacing:
  open: 2.5s, then 1.3s, then 0.64s, then 0.32s, last second 0.16s
  worlds: 15-25 in 15s, some may come back mirrored
  words: first at 5s, one word per 6-9 worlds, the last word stays for up to 15
  close: { rim to ring: 1.95s ease in-out, name: 0.8s fade from blur, hold: 2.2s, back to the start: 1.6s }
sound:
  music: { piano and strings, sparse then full, lift on the first fast cut }
  sfx: none
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none
safety: when cuts are faster than 0.3s, use dark worlds only
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/rim-atlas/) again and compare: every move in your video matches its clip there.
- Flip between any two shots: the curve is in the same place.
- Every cut lands on a beat, and the first fast cut lands on the lift.
- The word reads easily on every world, and nothing covers more than a small part of it.
- No fades, wipes or slides anywhere before the ending.
- The fastest second does not flash between light and dark.
- Three frames from your video look like the same series as `examples/keyframes/`.
- The final file plays from start to end with sound.
