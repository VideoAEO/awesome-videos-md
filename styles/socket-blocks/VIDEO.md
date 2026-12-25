# Socket Blocks video style

A calm explainer with a presenter. The page is white. A tall card with the speaker's face sits beside a wide black panel. As they talk, bright flat-shaded blocks drop into grey sockets and boards, one for each thing they name, and wires draw on between them. Now and then it cuts to the speaker full frame.

## At a glance

| | |
|---|---|
| **Good for** | Explaining how a system, a process or a set of connected tools works. YouTube videos from 4 to 12 minutes. |
| **Not good for** | Product demos with lots of screens, fast promos, emotional stories. |
| **Best audience** | Buyers and teams who want to understand something technical, on YouTube or a help page. |
| **Pros** | Clear and friendly. Free tools only, apart from the optional AI face. No 3D software. |
| **Cons** | Leans on a good voice and script, because there is little else on screen. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/socket-blocks
```

Then open and look at every image in `styles/socket-blocks/reference/` and pull a few frames from `styles/socket-blocks/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/socket-blocks/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note what the panel shows, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Blocks, boards, wires and titles | **JavaScript canvas**, filmed frame by frame in Chrome with Playwright, starting from `kit/moves/` | Required, free |
| Presenter | **HeyGen** (your digital twin or a stock presenter) | Your own webcam or camera footage. No face: make the panel full width |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Your own voice from the face footage |
| Font | Figtree. Included in `kit/moves/` | Already included |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The subject, and the three to six parts it is made of | Presenter footage (1920x1080 or larger), a logo |
| Thought leadership | The idea in one sentence and its three to six parts | Presenter footage, a logo |

**General vibe (no product files):** an explainer or thought leadership video can use blocks and plain icons only. Never show made-up results as if my product made them.

**Does not make:** promo, product demo, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up bookkeeping tool called "Tallyhutch". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, silent) | Watch it first, start to end. It squeezes every move together, so a real video is much slower |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six more moments, most caught halfway | The target for the opening pill, the filling track, the dropping key, the threads and the lifting plates |
| `kit/` | The code for every scene | Start from this code. Change the words, blocks, icons and colours. Keep the shading and the timing |

Copy the look, not the content: use my subject and my words, not our bookkeeping story.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the panel on top and the face card below it, at the same width.
- **Page.** White, `#FDFDFD`, with a margin all round.
- **Panel.** Near black `#1B1C1E`, about 69% of the width and 74% of the height, corners 42 px. Mostly empty.
- **Face card.** As tall as the panel, about 24% of the width, 24 px away from it, with a thin `#4D9DE4` rim. Use the footage exactly as filmed. Never cover the face.
- **Blocks.** Four bright colours: cobalt `#4A6CF7`, coral `#FF6A4D`, amber `#FFB31F`, green `#17A673`. If I have brand colours, use those in their place. Each block is one flat colour in three shades: top 20% lighter, left side plain, right side 24% darker. No shadows, outlines or textures.
- **Angle.** Most blocks sit at a 30 degree isometric angle. In before-and-after scenes they face front, with a slanted top and side.
- **Tracks and boards.** Light grey, `#D5D8DC` and `#E9EBEF`, with sockets sunk in a darker grey. A socket has the shape of the block it waits for.
- **Wires.** Cables `#A3A9B1`, 10 px. Tidy pipes `#CFF1E3`, 12 px, right-angle turns only. Loose threads 3 px, many colours, curved.
- **Bar.** A thin strip in the four colours, in uneven lengths, under titles.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

All Figtree. Sizes at 1080p.

- **Title card:** Bold, about 100 px, black on white, key words cobalt.
- **Typed question:** Bold, about 96 px, white on black, key words light blue `#7C97FF`.
- **Panel heading:** Bold, 40 to 50 px, one short line.
- **Labels:** Medium, 27 to 30 px, one to three words.
- **Pill:** SemiBold, 36 px, black on white.

## Motion and pacing

Nothing bounces or spins. A piece fades in while it drops a short way, a line draws to it, and then it stays perfectly still.

- **Pill.** A dot pops in low in the frame (0.2 seconds), stretches into a pill (0.5 seconds), holds while the line is spoken, then closes (0.4 seconds).
- **Bar wipe.** Colour bars run left to right and wipe the title card away in 0.4 seconds, then the panel and face come in behind them, about 0.4 seconds a row.
- **Typed question.** About 30 letters a second.
- **Blocks into sockets.** The empty track comes first. Each block fades and drops about 40 px in 0.3 seconds. A pale line then runs along the track and lights each block.
- **Board.** The board fades in alone. Keys drop about 0.3 seconds apart, each wired to the one before. A block outside it plugs in with one bent cable in 0.5 seconds.
- **Threads to pipes.** Threads draw on in about 0.45 seconds each, pull back in 0.3 seconds, then a hub drops in and tidy pipes reach it 0.15 seconds apart.
- **Layers.** Thin plates rise out of a hollow block, about 0.45 seconds each, each with a thin line to its label.
- **Cuts.** Hard cuts between the panel and the full-frame presenter.
- **Pacing.** In a real video, about two thirds panel and one third full-frame presenter. A scene lasts 6 to 72 seconds, but the drawing on the panel keeps changing. Time each block to the word that names it.

## Sound

- **Voice:** leads. One clear, close take for the whole script.
- **Music:** only under the opening (about 5 seconds) and the end card (about 15 seconds). This folder ships no music, and our example is silent. Ask me for a track, or find a public-domain (CC0) one and show me the source.
- **Sound effects:** none. The style is calm.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write one title, one question for the panel, and the spoken script. Beside each line, note the panel scene and which block lands on which word. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Colours.** Give each main idea one of the four colours and keep it for the whole scene.
3. **Cost check.** The blocks cost nothing. If I want an AI face or voice, tell me the HeyGen and ElevenLabs cost first.
4. **Sheet.** Film one frame per scene with `kit/moves/cap.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice and face.** Make or take in the voice, get the word timings, then make the face footage from the same audio, so the lips match.
6. **Build** the scenes from the pages in `kit/moves/`. Each scene is one function of time. Move the drop times to the word timings.
7. **Film** each scene with `cap.py`.
8. **Join and mix** with `kit/assemble.py` as the starting point. It makes a silent film; add the voice and music with ffmpeg.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the panel wide and the face card tall, side by side, at the same height.
- Do bring in one block for each thing you name, on the word that names it.
- Do give each idea one colour and keep it for the whole scene.
- Do shade every block the same way: light top, plain left, dark right.
- Do cut to the full-frame presenter when there is nothing to draw.
- Do leave most of the panel empty.
- Don't bounce, spin or float the blocks. They drop a short way and stop.
- Don't put shadows, glows or textures on them. Flat shades only.
- Don't use more than four bright colours.
- Don't write paragraphs on the panel. One typed question, or labels of one to three words.
- Don't cover the face with a card or a label.
- Don't copy the example's words, name or bookkeeping story. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Socket Blocks
format: 16:9   # all sizes below are at 1920x1080
layout: { page: "#FDFDFD", panel: 69% wide x 74% high, face card: 24% wide, same height, gap 24px, radius 42px }
presenter: { tall card beside the panel, blue rim "#4D9DE4" 6px; full frame about a third of the time; footage as filmed }
panel: { bg: "#1B1C1E", mostly empty }
blocks:
  colours: ["#4A6CF7", "#FF6A4D", "#FFB31F", "#17A673"]
  view: isometric (30 degrees), or front-facing with a slanted top and side
  shading: { top: 20% lighter, left: plain, right: 24% darker, no shadows, no outlines }
tracks and boards: { "#D5D8DC" and "#E9EBEF", sockets sunk in a darker grey }
wires: { cable "#A3A9B1" 10px, tidy pipe "#CFF1E3" 12px, threads 3px in many colours }
bar: { four colours in uneven lengths, 12px }
type:
  font: Figtree   # free, Google Fonts
  title: { weight: 700, size: ~96px, key words in blue }
  labels: { weight: 500, size: 27 to 30px }
motion:
  block-drop: { fade + drop ~40px, time: 0.3s, ease-out, no bounce }
  wire-draw: { time: 0.3-0.5s }
  block-gap: 0.2-0.6s inside a build
  typing: 30 letters a second
  pill: { dot 0.2s, open 0.5s, close 0.4s }
  bar-wipe: { out 0.4s, in 0.4s, about 1.2s in all }
  cuts: hard cuts between panel and full-frame presenter
sound:
  voice: leads
  music: opening and end card only
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/socket-blocks/) again and compare: every move in your video matches its clip there.
- Every block lands on the word that names it.
- Every block is shaded the same way: light top, plain left, dark right.
- Every wire touches both of its ends.
- No label or card covers the face, and the lips match the voice.
- Text and blocks stay perfectly still once they land.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
