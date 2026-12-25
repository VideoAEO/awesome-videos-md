# Rival Halves video style

A cartoon style for any "this or that" question. Two black-and-white characters each own a side, one red and one blue, and act out what it costs them. Chunky cut-paper titles sit in a bar on top, rooms are drawn in lines of one colour, and big numbers land on a board.

## At a glance

| | |
|---|---|
| **Good for** | Choices between two things: rent or buy, build or buy, this plan or that plan. Explainers of 2 to 6 minutes. |
| **Not good for** | Topics with one side or with five, product demos, and serious news. |
| **Best audience** | Anyone weighing up a decision, including people who are new to the topic. |
| **Pros** | Viewers always know which side they are on. The characters make dry numbers fun. No camera, drawing skill or image tool needed. |
| **Cons** | It only works for two sides, and good acting takes a few rounds of checking poses. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/rival-halves
```

Then open and look at every image in `styles/rival-halves/reference/` and pull a few frames from `styles/rival-halves/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/rival-halves/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write which side it belongs to and what the characters do. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the titles and reactions timed to it, and quiet music only if I want it, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Characters, rooms, titles and numbers | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Voice (optional) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Music (optional) | A calm track you have the right to use | Leave it out |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | A question with two sides, and the facts or figures for each | Two brand colours to replace red and blue, a logo for the end card, an idea for the two characters |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead what the two sides are and who the two characters should be. They must be easy to tell apart by body shape and hair.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: brothers Otis and Ivo, and one trip by train or by plane. The trip and its times are made up.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (30 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the characters, the titles, the rooms and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: give me my own characters and question, not Otis, Ivo and the trip, unless I ask for them.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second.
- **Sides.** One colour per side, in three strengths: a dark line, a strong title bar and a soft background. The split is exactly half and half.
- **Characters.** Only black and white, so they stand out on both sides.
- **Edges.** Slightly uneven, as if cut with scissors, and the same on every frame, so nothing shimmers.
- **Colours.** Red bar `#D23716`: title bar, side A. Coral `#FB8870`: background, side A. Dark red `#9A2114`: lines and drawings, side A. Navy `#1F2387`: title bar and lines, side B. Soft blue `#7BC7E7`: background, side B. Bright blue `#16A8E8`: objects and title squares, side B. Yellow `#FAE150`: opening card, and the thing to look at. Mint `#8DE8DA`: outdoor sky. Leaf `#A9BE12`: outdoor trees. Black and white `#050505`: the characters.

### On-screen type (set in code)

- **Titles in the bar:** Titan One, about 205 px, smaller for long lines. White, wide letter spacing.
- **Names and first titles:** Titan One on paper squares, about 150 to 170 px. White letters, crooked squares in two shades.
- **Big questions:** Bebas Neue on flaps, about 300 px. White on dark red or navy squares.
- **Numbers:** Bebas Neue, about 230 to 430 px. White on dark red or navy squares.
- **Labels and stamps:** Bebas Neue, about 65 to 80 px. White on the side colour, or the side colour on cream.

## Shot types

1. **Both sides.** The home shot. One character per half, each with their own title bar.
2. **One-colour room.** The room is only lines in the colour of that side. The character and one yellow object stand out.
3. **Close and quiet.** A half figure in the same kind of line room, with something moving outside.
4. **Round world.** No bar and no sides. The ground is part of a huge circle that turns under their feet.
5. **Number card.** No characters yet. One heading and one number fill the frame, in ours as a station board.
6. **Face off.** Both heads, very large, for the start or end of an argument.

## Motion and pacing

Characters get 8 drawings a second and hold perfectly still in between. Backgrounds, bars and slides move smoothly at 24 frames a second.

- **Meet the two sides.** Frame: grows from nothing in about 0.4 s, in four steps. Character: In ours they pop up from below and settle in 0.4 s.. Name: one paper square at a time, 0.125 s apart, never fading. Second side: starts about a second after the first, or a little later, and mirrors it.
- **One split screen, two reactions.** Bars: slide down in 0.5 s and push the characters down with them. Hit: in our version a stamp lands and the character squashes on the same drawing, then stretches on the next. Contrast: Otis gets one stamp, Ivo gets three. Title: arrives in paper squares only after the action, so the action explains the word.
- **Throw, stack, repeat.** Cycle: five drawings per throw: bend, lift, swing, follow through, rest. One throw every 0.625 s. Flight: the object turns once in about half a second, on a curve. Pile: grows in plain sight, and wobbles at the end. Title bar: the words swap with a hard cut while the picture carries on.
- **A list in the title bar.** Bar: each new point replaces the last, about one a second. Acting: one small action, held: he sips for a full second with his eyes shut, then smiles. Outside: the view slides past in layers: near poles fast, far hills slowly. Yellow: only the mug and the bun carry a second colour.
- **The ground is a big wheel.** Turn: the whole scene rotates slowly around a centre far below the frame. Layers: far town slowest, trees quicker, front grass fastest. Walk: 8 drawings a second, six drawings for a full step cycle. Visitors: In ours a train and a plane pass, and each brother cheers for his own side.
- **The number lands, then gets a rival.** Question: two big lines for about a second, then they shrink into one small heading in three quick steps. Number: appears about 15% too large and settles in 0.2 s. Rival: the other half slides in for 0.5 s and squeezes the first to half width. Reaction: In ours the brothers pop up below: one cheers, one puts a hand over his face.
- **Shots:** a new picture every 4 seconds on average. Hard cuts.

## Sound

- **Voice (optional):** one calm narrator leads. The characters never speak, they only act.
- **Music (optional):** quiet, about 15 dB under the voice. None is included.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower. Our example is silent.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and which side it belongs to with what happens in the picture. Give both sides a fair hearing. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Characters.** Build my two characters from the kit's body shapes, hair, hands, mouths and eyebrows. Use the same two in every scene.
3. **Shots.** Pick one of the six shot types for each beat. Say which side it is, what the title bar reads, and how the character reacts.
4. **Stills.** One finished still per shot, drawn with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/scenes.js`. Time each title and each reaction to its word.
8. **Render** with `run.sh`, then join the scenes with `assemble.py` and add the sound with ffmpeg.
9. **Check** a frame every half second: hands join the arms, nothing covers a title, each side keeps its colour.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick a question with exactly two sides, and give each side one colour for the whole video.
- Do open each part with the name of its side in the title bar, then swap in the point you are making.
- Do let the characters react: a squash, a look, a raised eyebrow.
- Do hold each character drawing for three frames, and keep it dead still in between.
- Do draw rooms in one line colour, so people and yellow objects stand out.
- Do come back to the split screen whenever you compare.
- Don't colour the characters. Black and white is what lets them cross sides.
- Don't fade things in. They pop, slide or cut.
- Don't let the uneven edges shimmer or the words shake.
- Don't use yellow for more than one or two things at a time.
- Don't add a third side. Make a second video instead.
- Don't copy the example's story or words. Copy the look.

## Style values

```yaml
style: Rival Halves
format: 16:9
colour:
  side-a: { bar: "#D23716", background: "#FB8870", line: "#9A2114", pale: "#FDB4A4" }
  side-b: { bar: "#1F2387", background: "#7BC7E7", line: "#1F2387", object: "#16A8E8" }
  highlight: "#FAE150"
  outdoors: { sky: "#8DE8DA", ground: "#37A873", path: "#FFF7CF", trees: "#A9BE12" }
  characters: { black: "#050505", white: "#FFFFFF" }
layout:
  title-bar: top 24% of the frame
  split: exactly half and half
type:
  title: Titan One, white, 205px, letter spacing 0.12em
  tiles: Titan One on crooked paper squares, 150-170px
  number: Bebas Neue on flaps, 230-430px
  label: Bebas Neue, 65-80px
edges: slightly uneven, same pattern on every frame
characters:
  drawings: 8 per second (hold each for 3 frames at 24 fps)
  between drawings: no movement at all
  reaction: squash for one drawing, stretch for the next, then settle
motion:
  cuts: hard
  frame-in: 0.4s in four steps, overshoot 5%
  bars-in: 0.5s slide down
  title-letters: 0.125s apart, no fade
  number-in: from 115%, settles in 0.2s
  other-half-in: 0.5s slide, first half squeezes to 50%
  bar-text-change: hard cut
  round-world: turns about 4 degrees a second, near layers faster
pacing: { new picture: every 4s on average }
sound: { one narrator, music about 15 dB under, final mix about -14 LUFS for YouTube }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/rival-halves/) again and compare: every move in your video matches its clip there.
- Characters hold completely still between drawings.
- Each side keeps its own colour from start to end.
- The two characters look the same in every scene.
- Words are still, spelled right, and stay up long enough to read twice.
- Every fact and figure came from me.
- The final file plays from start to end.
