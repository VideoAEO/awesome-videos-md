# Blacklight Zoo video style

Little glowing creatures act out your explanation on a pure black stage. Each one is two bright colours melting into each other, with a soft pool of its own light underneath. Words are typed in white with a neon edge, small squares rise like sparks, and the camera makes slow moves while the characters do the quick ones.

## At a glance

| | |
|---|---|
| **Good for** | Big or invisible things that are hard to film: technology, space, biology, money. Explainers of 2 to 20 minutes. |
| **Not good for** | Showing a real product or app screen, and anything that needs a light, airy brand look. |
| **Best audience** | Curious viewers who like science and tech stories. |
| **Pros** | No camera, presenter or drawing skill needed. The characters are drawn in code, so they look the same in every scene, and the only paid tool you need is Claude. |
| **Cons** | Dark frames can look dull on a dim phone. Each new creature takes some care to get right. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/blacklight-zoo
```

Then open and look at every image in `styles/blacklight-zoo/reference/` and pull a few frames from `styles/blacklight-zoo/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/blacklight-zoo/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Voice (optional) | **ElevenLabs**. Pick a voice that is curious and clear, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | A public-domain (CC0) track | Leave it out |
| Assembly | ffmpeg, and the fonts Sometype Mono and Montserrat (in `kit/`) | Free |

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

The folder holds our own example: Nib, a small sea slug, shows why deep-sea animals glow. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse Nib and the show Murkle.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 60 frames a second, so movement is smooth.
- **Stage.** Pure black. Light from below, or from the creatures themselves. Red is only for danger.
- **Creatures.** A two-colour blend, no outline, black eyes with a white glowing pupil. One body part that can act, such as ears or feelers.
- **Never still.** They float 6 to 9 px and blink every one to two seconds.
- **Giants.** Show only an edge, an eye and teeth.
- **Sparks.** Small squares, some hollow, that rise and fade.
- **Colours.** Black `#000000`: the stage. Deep blue `#063A58`: pool of light below. Magenta `#E0147F`: Nib, sparks, chapter glow. Tangerine `#FF8420`: Nib’s foot, warm light. Violet `#7A12FF`: ears, tags, tentacles. Teal `#0C9A93`: cool creatures, tags. Lime `#B6F25E`: edges of cool creatures. Glow cyan `#5CF2FF`: ear tips, light rings. Mint `#5DFFAB`: edge light, big numbers. Alarm red `#7A0410`: the stage in danger.

### On-screen type (set in code)

- **Big words:** Sometype Mono Bold, 176 to 210 px. White with a coloured neon edge.
- **Small line above:** Sometype Mono, 46 to 54 px, wide spacing. Typed, about 23 letters a second.
- **Speech:** Sometype Mono, 37 to 46 px. Typed in a slanted colour box.
- **Name tags:** Montserrat Bold, 42 to 46 px. White on a two-colour bar.
- **Source line:** Sometype Mono, 34 px. Quiet blue-grey, bottom left.

## Shot types

1. **Meet the character.** One creature floats in the middle over its own small patch of light, with a name tag below.
2. **The crowd.** The camera has pulled back and the dark is full of neighbours, each lighting the water around it.
3. **Tiny and giant.** Nib is small beside a warm light. The hunter is nearly all black, drawn by its green edge, one pale eye and its teeth.
4. **Chapter card.** A typed line, one glowing phrase, and the character sitting behind the letters.
5. **Alarm.** Same creature, same place, but everything has turned red and violet, and teeth close in from above and below.
6. **The crowd is the chart.** Hundreds of creatures form a disc and a quarter of them go dark, so you can see the number.

## Motion and pacing

- **A creature wakes up in the dark.** Light first: a blue pool grows for about 1.3 s while the body is only a dark shape. Peek: one ear lifts, then the eye beside it opens. Lights on: both ears spring up, both eyes open wide and colour floods in, all in about 0.3 s. Name tag: uncovered from the bottom edge up in 0.3 s. The words stay still.
- **A chapter card with someone behind it.** Small line: typed at 12 to 23 letters a second. Big words: fade up as a glow in 0.4 s and then hold still. Peek: ears first, a short wait, then the whole face pops up. Length: about 4 s.
- **One becomes many, then a number.** Pull back: one slow camera move, 2.6 to 10 s. Neighbours: each one switches on with a small bounce and sends out a ring of its own colour. The disc: cut to hundreds of creatures turning into place in 1.5 s. The number: a quarter of the disc goes dark in 0.75 s, and the words are typed beside it.
- **The small light belongs to something big.** Tiny light: for 2.5 s there is only Nib and a friendly glow. Reveal: a green edge draws the giant in 0.7 s. Its body stays black. Eye: opens, then rolls down to look at Nib. Reaction: ears up, then flat. The mouth of the giant opens a little more at the end.
- **The whole stage changes its mind.** Turn red: stage, creature and shadow change colour in 0.24 s. Wind up: Nib frowns and squashes down for about 0.3 s before the big move. Flash: rings of light spread from Nib and wash the red away. Speech: a slanted box pops in and the words are typed into it.
- **A web of light turns out to be alive.** Grow: threads run out from the middle and a small diamond lights at the end of each, ring by ring, about 0.3 s a ring. Signals: white sparks run outward along the threads. Pull back: about 1.3 s, until the web is the inside of a jellyfish. Eyes: they open last, in 0.3 s, and Nib pops up on top.

## Sound

- **Voice (optional):** curious and clear. It leads, and the pictures follow its words.
- **Music (optional):** electronic, about 15 dB under the voice.
- **Sound effects (optional):** chimes, ticks and low rumbles, only if I ask.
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

- Do start the story from black, and let light bring in each new thing.
- Do give each creature two bright colours that melt into each other. The star can have an extra colour, like Nib’s ears.
- Do pick one body part that can act, like Nib’s ears, and let it react before the face does.
- Do turn the crowd into the chart when you have a number to show.
- Do save red for danger, so it means something.
- Do keep one slow camera move going while the characters do the quick things.
- Don't fill the frame with colour. Without the black, nothing glows.
- Don't light up a giant completely. An edge, an eye and teeth are scarier.
- Don't let words shake, slide or drift while people read them.
- Don't use more than one glowing phrase at a time.
- Don't give every creature the same shape. The fun is in the variety.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Blacklight Zoo
format: 16:9, 60 fps
stage: { background: "#000000", pool: "#063A58" from below, danger: "#7A0410" }
creature:
  body: two-colour gradient, no outline
  pairs: [["#0C9A93","#B6F25E"], ["#7A12FF","#E0147F"], ["#FF8420","#FFC02E"], ["#1C5CFF","#3FC4FF"]]
  eyes: black, white glowing pupil
  under it: a soft ellipse of its own colour
  idle: float 6-9px, blink every 1-2s
sparks: squares 7-20px, some hollow, rise 150-350px and fade
type:
  big: Sometype Mono 700, 176-210px, white, neon edge
  small: Sometype Mono 600, 46-54px, letter-spacing 9-10px
  speech: Sometype Mono 600, 37-46px, slanted gradient box
  tag: Montserrat 700, 42-46px, gradient bar
motion:
  lights-on: 0.3s
  colour-flip: 0.24s
  tag-uncover: 0.32s, words stay still
  typing: { titles: 23 letters/s, small text: up to 46 letters/s }
  camera-pull: 1.3-10s, ease in and out
  reaction: wind up 0.3s, pop 0.15s, settle 0.5s
  web: 0.27s per ring, diamonds at the thread ends
pacing: { average cut: ~6s, chapter card: ~4s }
sound: { voice first, electronic music about 15 dB under it, chimes, ticks, low rumbles, final mix about -14 LUFS for YouTube }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/blacklight-zoo/) again and compare: every move in your video matches its clip there.
- Most of the frame is black.
- Every creature has two colours, and the shapes are not all the same.
- Red appears only when something is wrong.
- Only one glowing phrase at a time, and it holds still.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end.
