# Countertop Cast video style

Everyday objects get big eyes, clay lips and fuzzy pipe-cleaner arms, then act out an explainer like a tiny sitcom. The set is a real-looking kitchen counter filmed with a close-up lens: green tile, oak, late sun. When things go wrong it cuts to somewhere cold and blue. All of it is real 3D, built in Blender by Claude.

## At a glance

| | |
|---|---|
| **Good for** | Explaining how something works to people who are not experts, and friendly brand stories. 30 seconds to three minutes. |
| **Not good for** | App demos, breaking news and very serious topics. |
| **Best audience** | Curious viewers and buyers, on YouTube, a website or social. |
| **Pros** | Looks filmed, with real acting. No camera, studio or 3D skill needed. The cast can be made from your own products. |
| **Cons** | Slow to render: our 28 seconds took about two hours on a four-core computer. It needs a script with a small story in it. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/countertop-cast
```

Then open and look at every image in `styles/countertop-cast/reference/` and pull a few frames from `styles/countertop-cast/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/countertop-cast/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what each character says, from my content, and beside each line write what they do, where, and with which prop. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with a voice for each character if I want voices (or subtitles if I don't), the acting timed to it, and light music (no sound effects unless I ask), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude Opus 5.6** (Claude Code) | Required. Simpler models struggle with the 3D characters |
| Characters, sets, light, motion | **Blender** as a Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Character voices (optional) | **ElevenLabs**, one library voice per character, with word timings | Record the voices yourself, or use subtitles and music, as our example does |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Subtitles, joining, encoding | Pillow and ffmpeg | Required, free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | One to four photos of the objects that should become characters, a logo or name for the ending, a brand colour for the limbs |

**General vibe:** use made-up characters and a made-up brand. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead which objects should be the characters, and suggest three casts that fit the topic. Never use a character, toy or mascot people already know.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Nub, a worn bar of soap, finds out he can't clean a greasy pan alone.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (28 s, 16:9, music, subtitles, no voice) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the characters, the sets and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: give me my own characters, set and story, not Nub and the pan, unless I ask for them.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second, every frame new.
- **Bodies.** Real objects at true size, a little worn: veins in the soap, grain in the wood, holes in the sponge. Light passes slightly into soft materials.
- **Faces.** Big white eyeballs with ink pupils and lids in the body colour. Fuzzy dark brows. Lips are a clay tube, brighter than the body, with teeth and a tongue behind.
- **Limbs.** Pipe cleaner over wire, with visible fuzz. The length never changes.
- **Set.** One warm home place with props that belong there, and one cold place for the low point.
- **Lens.** 36 to 45 mm at f/1.6 to f/1.8, very close, so only the speaker is sharp.
- **Light.** Warm: low sun from a window. Cold: a blue window behind and one small warm light on the faces.
- **Colours.** Tile green `#2F6B60`: the wall behind the warm scenes. Oak `#D69868`: the counter, the ground for every warm scene. Pistachio `#B9C98A`: nub, the hero, only. Tangerine `#E0662B`: pipe-cleaner arms and legs. Coral lip `#E2573F`: clay lips, reels, flower pot. Bristle blue `#2F5E95`: the teacher's arms, small props. Cream `#E9DDC4`: eyes, crock, title letters. Pan navy `#0D2849`: the cold scenes. Moonlight `#98B2D6`: window light and rims in the cold scenes. Caramel `#C9761B`: the grease, a warm thing in a cold place.

### On-screen type

- **Subtitle:** Baloo 2 SemiBold. About 63 px at 1080p. White, soft dark shadow, one line, bottom centre. Only if there is no voice.
- **Chalk on the slate:** Gaegu Bold. A prop, not a caption. Three to six words and one drawing.
- **Poster:** Baloo 2. A prop, not a caption. Three short words.
- **End name:** Baloo 2 ExtraBold, in 3D. About 60% of the frame wide. Letters cut like soap, standing on the counter.

## Shot types

1. **Chest-up, talking.** The home shot. Face and hands fill the frame, and the room behind is soft.
2. **The teacher and the slate.** One character, one prop and one drawing that holds the idea.
3. **The line-up.** Everyone in a row at eye level. The joke is in who reacts first, and who is late.
4. **The drill.** One silly physical task per shot, about a second each.
5. **The cold place.** Dark, blue and quiet. The hero is small and the problem is big.
6. **The idea from above.** The characters make the diagram with their own bodies.

## Motion and pacing

- **Drop into the tiny world.** Start: a normal kitchen counter, held for about a second. The cast is already there, tiny, at the back. Dive: the camera rushes down to counter height in about 0.9 s, with motion blur. Focus: it goes from sharp everywhere to a thin slice, which is what makes the set feel tiny. Entrance: the hero runs in late, stops, and pretends nothing happened.
- **Talk, then whip across the room.** Mouth: a new shape every 2 to 3 frames, worked out from the words in the line. Body: leans and dips with each phrase. One hand makes the point. Blink: 4 to 6 frames, usually at the end of a phrase. Whip: the camera swings to the next speaker in about 0.35 s, blurred sideways. Prop: the pointer moves across the slate as she makes each point.
- **The question and the hands.** Hold: the teacher asks, and nobody moves. Eyes: everyone stares at the teacher. Only the lids and pupils move. Hands: arms shoot up a few frames apart, never all at once. Hero: he is last, and he has to check his own hands first.
- **Three drills in three seconds.** Cuts: hard cuts, about one second a shot. Drills: running on a thread reel, holding up a drop of water, sliding on his back. Camera: slightly tilted, low, and different each time. Slide: the camera chases him, so he stays readable while the room smears.
- **Alone in the cold.** Cut: straight from sun to blue. No fade. Big face: he pokes it. The grease slowly opens its eyes, bored. Effort: a lean, a shake, then his feet go. Beat: he sits there. The grease smiles. Almost nothing else moves.
- **Everybody grabs on.** View: from above, so the crowd draws the diagram. Arrivals: one soap every 0.2 s. The grease squashes a little at each grab. Hands: one hand stays on the grease, the other reaches out into the water. That is the whole idea in one picture. Lift: a small dip first, then the whole ring rises. Light: the blue warms up over about 1.5 s, and bubbles float past. Faces: every worried mouth turns into a grin as they lift.
- **Acting order:** eyes first, then the head, then the hand. A small overshoot, then hold.
- **Shots:** talking scenes 3 to 12 seconds, one burst of quick shots of about a second each, one slow finish. Hard cuts, apart from the whip across the room.

## Sound

- **Voices (optional):** one clearly different voice per character. Mouth shapes are timed to the words. Without voices, show each line as a subtitle.
- **Music:** light and playful, about 15 dB under the voices. `sounds/music.ogg` is included.
- **Sound effects (optional):** small, real ones, only if I ask. None in our example.
- **Mix:** -14 to -16 LUFS with voices, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** One small story: someone is wrong, gets taught, fails alone, then gets it. Two columns: what is said, and what happens. Put the main idea into something the characters do with their bodies. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Characters.** Build each one in `kit/cast.py` and render a test still: neutral, talking, worried, grinning.
3. **Set.** Build the warm place and the cold place in the style of `kit/kitchen.py`.
4. **Stills.** One still per shot at low quality.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voices.** If I want them, make them or use my recordings, and get the time of every word.
7. **Act.** Write each shot in the style of `kit/film.py`: every pose is a list of times and values.
8. **Rough pass.** Render every second frame at 384x216 with 4 samples. Watch it and fix the acting now, not later.
9. **Full render** at the size I chose (our example is 1280x720). For a tall or square video, move the cameras in `film.py` first, because they are framed for 16:9. Two jobs side by side on four cores. Finished frames are skipped if you start it again.
10. **Join** the shots and add subtitles and sound with `assemble.py`.
11. **Check** a frame every half second: hands reach what they hold, feet stand on the floor, nobody passes through a prop, no black glass.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick objects that belong to your topic, then give each one a job in the story.
- Do let the eyes move first, then the head, then the hand.
- Do keep limbs the same length in every shot. They bend, they never stretch.
- Do build the set at true size and film it with a close-up lens, so the background goes soft.
- Do turn the idea into something the characters do with their bodies.
- Do let one character be wrong at the start.
- Don't make the objects smooth and plastic. Soap has veins, wood has grain, sponges have holes.
- Don't use a mascot or character people already know.
- Don't cover the picture with captions or labels.
- Don't keep every shot short. The jokes need a pause.
- Don't shake the camera or the words.
- Don't copy the example's story or characters. Copy the look.

## Style values

```yaml
style: Countertop Cast
format: 16:9, 24 fps, smooth (every frame is new)
made-in: Blender (Cycles), run by Claude through Python
colour:
  warm: { tile: "#2F6B60", oak: "#D69868", cream: "#E9DDC4" }
  cold: { pan: "#0D2849", moonlight: "#98B2D6" }
  cast: { hero: "#B9C98A", limbs: "#E0662B", lips: "#E2573F", grease: "#C9761B" }
characters:
  body: a real object, worn, with its true material
  eyes: big white balls, ink pupils, lids in the body colour
  lips: clay tube, brighter than the body
  limbs: pipe cleaner over wire, fixed length, visible fuzz
  brows: fuzzy, dark, they carry the mood
lens:
  close-up: { focal: 40-45mm, aperture: f/1.6, focus: on the eyes }
  group: { focal: 36mm, aperture: f/1.8 }
light:
  warm: low sun through a window, soft fill
  cold: blue window behind, one small warm light on the faces
motion:
  mouth: new shape every 2-3 frames
  blink: 4-6 frames, at the end of a phrase
  gesture: 0.2-0.3s, a small overshoot, then hold
  order: eyes, head, hand
  dive-in: 0.9s with motion blur
  whip-pan: 0.35s with sideways blur
  quick-shot: 0.7-1.9s
  group-arrivals: one every 0.2s
  cold-to-warm: about 1.5s
type:
  subtitles: { font: Baloo 2 SemiBold, size: 63px at 1080p, only without a voice }
  everything-else: props in the set
pacing: { talking scenes: 3-12s, quick part: about 1s a shot, end: one slow finish }
sound:
  voice: one per character, or none with subtitles
  music: playful, light, about 15 dB under the voices
  sfx: none in our example
  master: { with voices: -14 to -16 LUFS, true-peak: -1.5dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/countertop-cast/) again and compare: every move in your video matches its clip there.
- Every character looks the same in every shot, with limbs the same length.
- The speaker's eyes are sharp.
- Mouths move with the words, and rest between lines.
- Words are still, spelled right, and stay up long enough to read twice.
- Every fact about my product came from me.
- The final file plays from start to end with sound.
