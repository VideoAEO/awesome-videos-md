# Aqua Inkblock video template

A graphics-only explainer that looks printed. Chunky black and white blocks stand up on pale aqua paper, thin lines join them, white capitals sit in black bars, and green or red shows what works and what fails. No presenter and no characters. Voice led.

## At a glance

| | |
|---|---|
| **Good for** | YouTube and website videos of 1 to 3 minutes that explain how a system works: security, payments, data, supply chains, software behind the scenes. |
| **Not good for** | People stories, and showing the real screens of an app. |
| **Best audience** | Business viewers who want a hard idea made simple. |
| **Pros** | Clear without sound tricks or pictures. Everything is drawn in code, so any step is quick to change and there are no image credits to buy. |
| **Cons** | Needs a tight script with one idea per scene. Long labels break the look. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/aqua-inkblock
```

Then open and look at every image in `styles/aqua-inkblock/examples/keyframes/` and pull a few frames from `styles/aqua-inkblock/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/aqua-inkblock/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the voice-over, from my content, and beside each line write which blocks, cards or label are on screen and what changes. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice-over, the blocks, lines and labels timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Blocks, lines, labels and numbers | HTML canvas filmed in Chrome, starting from `kit/ai.js` | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the font Libre Franklin | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The system to explain, its 4 to 6 steps, and any real numbers with where they come from | A logo for the last scene, a voice recording |

**General vibe:** labels and numbers must be mine and true. If I only want to see the look, use made-up ones and write "Made-up numbers" in small type at the bottom.

**How much face:** none. This template has no presenter.

**Does not make:** product demo with real screens, testimonial, talking head. Suggest a template from `styles/index.md` that does.

## Reference images

The folder holds our own example, for a made-up service called "Stowlane" that keeps spare copies of files. Every name, size and count is invented.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (41 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the words, numbers and objects; keep the block, the type and the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. The clips on the live page are cut from the same code, so they match it.

Copy the look, not the content: use my system, words and numbers, not Stowlane or its files.

## Look

- **Frame.** 16:9 at 30 frames a second. One sheet of paper from start to end. It never moves.
- **The block.** A white front with a thick black outline. The same outline repeats 10 times towards one far point, each a little smaller and fainter, so it reads as printed depth. All blocks in a scene share one far point.
- **Line drawings.** One thin black line, no fill, no shading. Only the small file icon is solid.
- **Colour jobs never change.** Green means it works. Red means it failed. Nothing else is bright.
- **My brand.** Only the paper changes: make it a pale, flat tint of my brand colour. Ink, green and red stay as they are. My logo goes on the last scene only.
- **Other sizes.** The kit is drawn for 1920x1080. For 9:16 or 4:5, set the canvas size, stack the cards, use fewer blocks in a row and place everything again. Keep the type sizes.

- **Aqua paper** `#A9E1E5`: the background, from start to end.
- **Dot teal** `#3F7F8C`: tiny worn print dots, very faint.
- **Ink** `#050607`: blocks, lines, labels, numbers.
- **Block white** `#F6FAFD`: the front of a block.
- **Signal green** `#22DD1E`: ticks, routes, the checked frame.
- **Signal red** `#D0301F`: the one thing that failed.
- **Stamp red** `#C4161C`: the square “no” stamp.

### On-screen type (set in code)

- **Label:** Libre Franklin ExtraBold, 60 px, 43 to 48 px beside codes and cards. White capitals, a little extra space, in a black bar 84 px high.
- **Big number:** Libre Franklin ExtraBold, 190 px. One digit on the front of each block.
- **Strip:** Libre Franklin ExtraBold, 72 px. White, in a green strip as wide as the frame.
- **Code:** Libre Franklin ExtraBold, 44 px. One fixed cell per letter, so nothing jumps.
- **Counter:** Libre Franklin ExtraBold, 44 px. White, in the black strip at the top of a card.

## Shot types

1. **The line drawing.** Two simple objects in one thin black line. Something happens to one of them.
2. **The block stairs.** Empty blocks joined by lines, with a label joined to the first one. Ticks land one by one.
3. **The deep rows.** The front row is sharp and white. Copies of it fade away behind.
4. **The route.** Cards with counters, joined by one thick green line.
5. **The close look.** The scene behind goes out of focus and two long codes take over.
6. **The crowd.** One frame turns out to be one of dozens, with a green strip across the middle.

## Motion and pacing

Things build in about a third of a second, then hold still while the voice explains.

- **Lines draw themselves.** A thin black line traces two simple objects in 0.4 to 1 s. A hairline opens into a black bar and the word rises inside it (0.25 s). One object does something simple. A red square with a slash lands, and the label swaps its word at the same time.
- **Blocks stand up.** Each block starts as a thin flat slab, 0.03 to 0.07 s after the one before, and stands up in 0.3 s. Thin lines link it to its neighbours. A green frame steps from block to block and green ticks draw in behind it.
- **One row becomes many.** Three small records slide out inside each block, then fainter copies of the whole row slide out behind it, 0.35 s each and 0.2 s apart. The label rolls up to its new words in 0.2 s.
- **A green line does the work.** Thin cards draw themselves and a black strip slides in with a counter. A thick green line with round corners runs from card to card, and each counter runs up when the line arrives. A card that fails turns red and drops to zero, then another card refills it.
- **The background steps back.** The scene blurs out of focus in 0.3 s and stays there, faint. A long code types on in just over a second, with grey scrambled letters ahead of the black ones. A small black tab names each box. Compare two codes side by side, stop on the wrong letter in red, then fix it.
- **One of many.** The scene turns out to sit inside a frame. The camera pulls back in 0.6 to 1.1 s and the frame becomes one of dozens. The crowd fades to a third, and a green strip crosses the whole frame in 0.3 s with the message.
- **Closing number.** One digit per block. As the number falls, the blocks it no longer needs fold flat. The last block turns green, then the name opens under it.
- **Between scenes:** avoid hard cuts. Slide, zoom or fold one scene into the next on the same paper, or keep the same blocks and move them into their next place. `CUT` in `kit/ai.js` shows how.
- **Pacing:** hold a finished picture for 1.5 to 3.5 seconds, up to 6, while the voice explains it.

## Sound

- **Voice:** leads everything. Leave short gaps between sentences.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Name the system and its 4 to 6 steps. Then two columns: what the voice says, and which blocks, cards or label are on screen. One idea per scene, labels of one to three words. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types. Decide what one block stands for, and never change it.
3. **Cost check.** The pictures spend no credits. Tell me the cost of the voice, if I use one.
4. **Stills.** One finished still per shot, made with the kit and my real words.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Make or get the recording, and get the time of every spoken word.
7. **Build** each scene from `kit/ai.js`, each label and tick on its spoken word. Scene lengths are in `BASE`, extra reading time in `HOLD`, and the order of the film in `CUT`.
8. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
9. **Check** a frame every half second: no clipped words, no label over a block's front, all blocks point at one far point.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do explain one system, step by step.
- Do use one block for one thing, every time.
- Do keep labels to one, two or three words.
- Do hold a finished picture until the voice has explained it.
- Do let green and red do the judging.
- Do carry the scene into the next one on the same paper.
- Don't add a third bright colour.
- Don't put full sentences on screen.
- Don't colour the blocks. They stay black and white.
- Don't let the blocks point at different far points in one scene.
- Don't move the paper or shake the words.
- Don't use made-up numbers in a real video.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Aqua Inkblock
format: 16:9, 1920 x 1080, 30 fps
colour:
  paper: "#A9E1E5"         # one sheet, never moves
  dots: "#3F7F8C"          # 1 to 2px, very faint, more at the edges
  ink: "#050607"
  block-front: "#F6FAFD"
  green: "#22DD1E"         # works, checked, travelling
  red: "#D0301F"           # failed
  stamp: "#C4161C"         # square with one slash, multiplied over the drawing
block:
  outline: 6 to 7px
  depth: the same frame repeated 10 times towards one far point, 5 to 8.5% smaller at the back
  inside-edge: the same steps, faint grey
type:                       # free, Google Fonts
  font: Libre Franklin ExtraBold
  label: 60px capitals, +5px spacing, white on a black bar 84px high (43 to 48px beside codes and cards)
  number: 190px, one digit per block
  strip: 72px, white on green, 150px high
  code: 44px, one fixed 38.5px cell per letter
line:
  drawing: 4 to 5px
  connector: 4px
  route: 14px, green, round corners
motion:
  block-up: 0.3s, neighbours 0.03 to 0.07s apart
  label-open: 0.25s to 0.35s, hairline then bar then word
  label-swap: 0.2s, words roll up
  tick: 0.14s
  rows-behind: 0.35s each, 0.2s apart
  blur: 0.3s, 22px, then 42% strength
  route: 0.35s to 1s
  counter: 0.5 to 0.7s
  pull-back: 0.6s to 1.1s
  strip: 0.3 to 0.4s
hold: 1.5 to 3.5s on a finished picture, up to 6s
sound: voice only, music optional at 18 dB below the voice
```

## Checks

Before you call the video done:

- Open the template's page (https://videoaeo.com/awesome-videos-md/aqua-inkblock/) again and compare: every move in your video matches its clip there.
- Every number said matches the screen.
- Green only means it works, red only means it failed.
- The paper never moves and no word shakes.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
