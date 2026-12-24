# Tangerine Monolith video style

A giant number built from tangerine blocks stands in a quiet, grey museum hall. It is the only bright thing there. A penguin waddles in, looks up at it, and pokes one block. The number starts to lean. The penguin turns and looks at us with a straight face. Then the number falls, the pictures jump on the walls, and one dry white line appears, followed by the name.

## At a glance

| | |
|---|---|
| **Good for** | Announcing a new version, a milestone or a big number, in 15 to 25 seconds. |
| **Not good for** | Showing how a product works, tutorials, testimonials or anything that needs explaining. |
| **Best audience** | People scrolling a social feed, press and existing customers, on X, LinkedIn, YouTube or a launch page. |
| **Pros** | People watch to the end to see it fall. Looks filmed, with free tools and no image or video model. |
| **Cons** | Slow to render: about 90 minutes for 21 seconds at 1280x720 on a computer with no graphics card. A different animal has to be modelled first. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/tangerine-monolith
```

Then open and look at every image in `styles/tangerine-monolith/reference/` and pull a few frames from `styles/tangerine-monolith/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/tangerine-monolith/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page for the moves. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full script from my content, as a shot list with the one line of text (add a spoken script only if I asked for a voice) and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, music and the voice if I asked for one, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it builds the hall, the number and the animal, and this style depends on that) | Required |
| The hall, the number, the animal and every shot | **Blender** through its Python module (`pip install bpy`), starting from `kit/` | Required, free |
| Dust, words, icon and the join | **Python** with NumPy, SciPy and Pillow, starting from `kit/` | Required, free |
| Music and sounds | The files in `sounds/`. Included, free to use | Already included |
| Voice (optional: the style works without one) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, or record the script yourself |
| Assembly | ffmpeg; the Hanken Grotesk font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | The number, letter or simple logo to build (a logo as SVG), the product name, one main colour, and one short, dry sentence | A second small joke for the pictures on the walls, a different animal |
| Social short | The number or letter, and one short sentence | A name for the end |

**General vibe:** a social short can use any number and a made-up name. Never present a made-up product or claim as if it were mine.

**Does not make:** product demo, explainer, tutorial, testimonial, talking head. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up product called "Pombrel 7". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (21 s, 16:9, with the sound) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six frames caught mid-move | The target for blur, the fall, the hop and the words |
| `kit/` | The code for the hall, the number, the penguin, the pictures and the shots | Start from this code. Swap the number, the colour and the words; keep the light and the timing |

Where a key frame and `examples/preview.mp4` differ, go by the video.

Copy the look, not the content: use my number, my colour and my words.

## Look

- **Frame.** The size I chose in stage 1. The kit is set to 1280x720 at 25 frames a second. For another 16:9 size, change `W,H` in `kit/config.py` and the size in `reset()` in `kit/base.py`; the words, dust and glow scale with it. Full HD takes about twice as long to render. For 9:16, move the camera back so the fallen number still fits, and put the words above it.
- **Room.** One museum hall. Grey walls `#6A665C`, pale marble floor `#A8A59C` with dark bands, dark green stone pillars `#16201C`, old gold frames `#B98A3C`. The far corners fall into shadow.
- **Number.** Tangerine `#F0640F`, built from small blocks with tiny bevels and satin paint. Neighbouring blocks have slightly different tints, from `#C9400A` to `#F8923A`. About four times as tall as the animal. If I gave a brand colour, use it here and in the name, and keep everything else dull.
- **Animal.** Looks real, not like a cartoon: feathers, claws, wet eyes. It may share the number's colour in one small place, like the beak and feet here.
- **Pictures.** Serious old paintings with a small joke in them: here every sitter is a penguin.
- **Floor.** Polished enough to show a soft reflection of the number.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Hanken Grotesk SemiBold (free, Google Fonts), about 70 px at 1080p for the line and 87 px for the name, white, with a soft shadow.
- **No words** until the number is on the floor.
- **The line:** one dry sentence of two to five words. It snaps on and off.
- **The name:** same place, a little bigger. Each word arrives in orange, then turns white. Hold it for more than a second so it can be read. Then a small pixel animal drops onto the first letter, hops along the word and pokes the number, which tips over like the big one.

## Motion and pacing

- **Follow it in:** the camera pushes in slowly for 3.8 seconds and eases to a stop, at the animal's eye level. The animal waddles about 1.7 times a second and rocks 7 degrees each way.
- **Look up:** it takes a last step, stops for a moment, tips its head back 30 degrees in 0.55 seconds, then tilts it.
- **Tap, tap, push:** three taps about 0.4 seconds apart. The third one pushes a block in. The whole body leans, not just the head.
- **Lean:** the number creaks over in steps, to 2, then 5, then 6 degrees, while the animal looks straight at us.
- **Fall:** hang for half a second at 7 degrees, then 0.7 seconds down, slow at first, with real motion blur. Two small bounces in 0.4 seconds. The camera shakes for 0.3 seconds and is otherwise locked.
- **After:** the animal hops once, freezes, then looks at us and shrugs. Dust settles. Pictures hang crooked.
- **Words:** the line 1.4 seconds after the fall, held for 1.8 seconds. The name one word every 0.2 seconds.
- **Pacing:** set-up shots of 2.5 to 3.8 seconds, then one unbroken shot of 9 to 10 seconds. Hard cuts. 15 to 25 seconds in all.

## Sound

- **Music:** light plucked strings and bells, `sounds/music.ogg`. Stop it just before the fall and bring it back on the line.
- **Effects, few and real:** three knocks (`tap.ogg`), a small block rolling (`drop.ogg`, quiet), one heavy thud (`thud.ogg`, the loudest moment in the film).
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take, ElevenLabs public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, default settings, normal speed, with the music about 14 dB quieter than it.
- **Mix:** about -19 LUFS, true peak -2 dB or lower.

## What to edit in the kit

| To change | Edit |
|---|---|
| Size, shot lengths, the moment of the hit, the line and the name | `kit/config.py` (and the size in `reset()` in `kit/base.py`) |
| The number's shape | `seven()` in `kit/hall.py` |
| Where it turns and rests | the pivot in `numeral()` in `kit/hall.py`, `LAND` in `kit/shots.py` |
| The colour | the paint colours in `kit/hall.py`, `ORANGE` in `kit/comp.py`, and the two lines in `finish()` that clean up the orange (remove them for another colour) |
| When the words come and go, and where they sit | `LINE`, `WORDS`, `TO_WHITE`, `WALK`, `CX,CY` in `kit/comp.py` |
| Where the dust starts | `PUFF` in `kit/comp.py` |
| Where the animal or the camera is in the last shot | `topple()` in `kit/shots.py`, then `BOX` in `kit/config.py`, so the patch still holds the animal |
| Which frames become loops and stills | `MOVES`, `KF`, `RF` in `kit/assemble.py` |

## Build steps

**For the script (stage 2):**

1. **Shot list.** Write the joke as a shot list: how the animal comes in, what small thing it does, how the number falls, the one line, the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Build the number.** Change `seven()` in `kit/hall.py` to my number, letter or logo. Then work out how it falls: which edge it turns on and which edge lands. Set the pivot in `numeral()` and the resting angle `LAND` in `kit/shots.py`. It must still read lying down.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one, and give me the render time: time one frame of each shot and multiply.
4. **Stills.** Render one still per shot at full size, then run `kit/comp.py` on them to get the words on the last one. For a still from the end of the last shot, set `FULL=1` so the whole frame is drawn (`FULL=1 python shots.py topple stills/topple 230 231 1 10`).
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Test the moves.** Render every tenth frame at half size. Check that the beak meets the block, no foot sinks into the floor and the number rests on the floor, not through it.
7. **Render** each shot with `kit/shots.py`.
8. **Finish** with `kit/comp.py`: colour, dust and words.
9. **Join** with `kit/assemble.py`: the cuts, the music and the sounds.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the whole room dull so the number is the only bright thing.
- Do give the number real weight: a slow lean, a fast fall, a small bounce.
- Do use one animal that never reacts too much. Calm is funnier.
- Do hold the camera still for the fall and the name, apart from a short shake at the hit.
- Do hide small jokes in the background, such as the pictures on the walls.
- Do keep the words until after the fall.
- Don't add a second bright colour.
- Don't cut away during the fall.
- Don't write a long line. One dry sentence is enough.
- Don't make the animal talk, dance or wink. One hop and a shrug is the limit.
- Don't fade the words in. They snap on and off.
- Don't copy the example's penguin story, words or name. Copy the look.

## Style values

```yaml
style: Tangerine Monolith
format: 16:9 (1280x720 or 1920x1080), 25 fps
colour:
  number: "#F0640F"          # each block a slightly different tint
  number-dark: "#C9400A"
  number-light: "#F8923A"
  wall: "#6A665C"
  marble: "#A8A59C"
  dark-stone: "#16201C"
  gold: "#B98A3C"            # picture frames and trim
  words: "#FFFFFF"           # the name arrives in orange #FF7E22
type:
  font: Hanken Grotesk 600   # free, Google Fonts
  size: line 70px, name 87px, on a 1920px wide frame
  rule: no words until the number has landed
number:
  blocks: 14 wide, 20 tall, 5 deep, tiny bevels, satin paint
  height: about 4 times the animal
camera: { set-up: slow push, eye level with the animal, shallow focus, fall-and-name: locked }
moves:
  walk: 1.7 waddles a second, 7 degrees of rock
  look-up: 30 degrees in 0.55s
  lean: in steps, to 2, then 5, then 6 degrees
  fall: { hang: 0.5s, drop: 0.7s with an accelerating curve, bounce: 0.4s, camera shake: 0.3s }
words: { line: hard on, 1.4s after the fall, hold 1.8s, name: one word every 0.2s in orange, then white, icon: hops 0.17s a letter }
pacing: { set-up shots: 2.5-3.8s, last shot: 9-10s, cuts: hard, total: 15-25s }
sound:
  music: light plucked strings and bells, stops before the fall, back on the line
  sfx: { taps: 3, thud: 1, rolling block: quiet }   # real recordings
  master: { loudness: -19 LUFS, true-peak: -2dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/tangerine-monolith/) again and compare: every move in your video matches its clip there.
- The number is the only bright thing in every frame.
- You can read the number standing up and lying down.
- The thud lands on the exact frame the number touches the floor.
- No word covers the number.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim came from me.
- The final file plays from start to end with sound.
