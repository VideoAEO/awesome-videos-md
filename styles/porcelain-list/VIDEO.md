# Porcelain List video style

A calm vertical short where an expert explains one idea in a few points. A question pops up in a white box and stays there through a cut. A black squared page drops over the speaker like a blind, and a numbered list grows on it, one spinning tile at a time. Old framed portraits and a quote back up a point. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 1 to 3 minutes where an expert explains an idea in three to five points. |
| **Not good for** | App demos, news and anything that needs charts. |
| **Best audience** | Buyers and teams who like a clear, calm explanation. |
| **Pros** | Easy to follow with the sound off. Everything but the speaker and portraits is made in code, so there are no image credits to buy. |
| **Cons** | Leans on the speaker, so it needs a clear voice and a tight script. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/porcelain-list
```

Then open and look at every image in `styles/porcelain-list/examples/keyframes/` and pull a few frames from `styles/porcelain-list/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/porcelain-list/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content and my points, and beside each line write which page or camera size is on screen and which point lands. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the pages, points and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Pages, list, boxes and captions | HTML canvas filmed in Chrome, starting from `kit/pl.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Portraits (optional) | Public domain pictures from Wikimedia Commons or a museum | Leave them out |
| Assembly | ffmpeg, and the fonts DM Serif Text, Newsreader, Source Serif 4 and Inter | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | One question and three to five points, and footage of a person talking (1080p or larger, or an AI avatar) | One or two public domain portraits, one quote with its source, a logo |

**General vibe:** each point must make sense when read without the voice. Never invent a quote or give one to the wrong person.

**How much face:** recommend about half the video, in stretches of 4 to 14 seconds.

**Does not make:** product demo, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up show called "Plinthwick". The speaker is a HeyGen digital twin. The two portraits are public domain.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the words, pictures and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my question and points, and my own mark in the corner, not Plinthwick or its three steps.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the list on the left half and the speaker on the right.
- **Speaker.** Exactly as filmed: no colour change, no dark corners. Two sizes: full frame, and smaller in a window on white paper. Hard cuts between them.
- **Bottom sixth.** Leave it empty. Apps put their buttons there.
- **No accent colour.** The person is the only colour in the video. If my brand has a dark and a light colour, use them in place of black and white, and add nothing else.

- **Page black** `#030303`: the list, portrait and quote pages.
- **Squared line** `#1B1C1D`: faint squares on the black page.
- **White** `#FFFFFF`: number tiles, frames, words, question box.
- **Porcelain** `#F1F2F1`: the white page behind the speaker's window.
- **Ink** `#0B0B0C`: words in the question box, caption boxes.
- **Soft grey** `#A9ABAD`: job titles under the names.

### On-screen type (set in code)

- **Question box:** DM Serif Text, 80 px. One or two short lines in a single white card.
- **List title:** Newsreader Italic, 124 px. Two or three words, the same every time the list comes back.
- **List point:** DM Serif Text, 58 px. Up to two lines beside the number tile.
- **Number tile:** DM Serif Text, 58 px in a 92 px square. Black number on white.
- **Quote:** Source Serif 4, 92 px. Two lines, with the key words underlined.
- **Name under a portrait:** DM Serif Text, then Inter, 60 px, 37 px. Who they are, then what they did.
- **Caption:** Inter Bold, 42 px. Two to seven words. In a black box over footage and white paper, with no box on the black page.

## Shot types

1. **The close-up.** The speaker fills the frame, with the question box on the chest.
2. **The white page.** The same speaker, smaller, in a window on white paper. The box overlaps the edge.
3. **The list.** Black squared paper, an italic title and number tiles down the left.
4. **Half and half.** The list keeps the top half while the speaker talks below it.
5. **The framed portrait.** One old picture in a thin white frame, with the name under it.
6. **The quote.** The portrait shrinks to the top. Two lines of serif sit under it.

## Motion and pacing

One thing moves, then everything rests while the voice makes the point.

- **The question that stays.** Open: The white box grows from a small card to full size in 0.3 s, words included. Stay: The camera cuts to the other shot, but the box does not move. Place: It sits on the chest, below the chin. White page: The second shot puts the speaker in a window on white paper.
- **The blind.** Drop: A black page comes down over the speaker in about 0.9 s. It starts gently, rushes through the middle and lands softly. Hold still: The footage does not slide. It is only covered. Title: The italic title rises out of its own line as the page lands. First point: The number tile and its words follow about 0.8 s later.
- **The blind stops halfway.** Lift: The page lifts, but only to the middle of the frame. Share: The point stays readable while the speaker explains it below. Caption: The caption moves down, to stay off the mouth. Close: The page drops shut again for the next point.
- **The number tile.** Dim: Earlier points fade to about half. Spin in: The tile grows from a dot and turns until it sits square, in 0.6 s. Words: The words rise beside it, one line after the other. Recap: At the end the points light up again, one at a time.
- **The framed portrait.** Frame: A white line draws the frame in 0.7 s. For a faster feel, let the whole portrait cut in. Picture: The old portrait rises inside it. Name: The name comes up first, then what they did. Hold: Nothing moves for about 2 s.
- **The quote and its underline.** Shrink: The portrait shrinks to the top, so you know who is talking. Lines: The two lines rise one after the other, in about 0.45 s each. Wait: A short pause, so people can read it. Underline: A thin line draws under the key words in 0.9 s, as the voice says them.
- **Pacing:** a list page holds for up to 12 seconds, a portrait for 3 to 10. Bring the same list back for every point, with one more line each time.

## Sound

- **Voice:** leads everything. Bring in each tile as the voice says its point.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Find the one question and the three to five points. Then two columns: what the speaker says, and which page or camera size is on screen. If you use a quote, give me its source. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The pages spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real words.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Words.** Put my title and points into `TITLE` and `ITEMS` in `kit/pl.js`, and my question into `ask`.
8. **Build** each move from `kit/pl.js`, each tile and caption on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the eyes or mouth, no clipped words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do use one list for the whole video, and bring it back for every point.
- Do keep three points, or five at most.
- Do write each point so it makes sense with the sound off.
- Do keep the question box in the same place when the camera cuts.
- Do use old public domain pictures, and check the name, the date and the quote.
- Do leave the bottom sixth of the frame empty, where apps put their buttons.
- Don't add a third colour. Swap black and white for your brand's dark and light instead.
- Don't slide the footage when the black page comes down.
- Don't put two portraits on one page.
- Don't use a quote you can't trace to a source.
- Don't cover the mouth with the question box.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words or name. Copy the look.

## Style values

```yaml
style: Porcelain List
format: 9:16, 1080 x 1920, 25 fps
colour:
  page: "#030303"            # with faint squares
  squares: "#1B1C1D"         # 2px lines, 49px apart
  white: "#FFFFFF"           # tiles, frames, words, question box
  white-page: "#F1F2F1"      # behind the speaker window
  ink: "#0B0B0C"             # box words, caption boxes
  small-print: "#A9ABAD"
type:                        # all free, Google Fonts
  points, names, questions: DM Serif Text
  list-title: Newsreader Italic
  quote: Source Serif 4
  captions: Inter Bold
  question: 80px
  title: 124px
  point: 58px
  quote-size: 92px
  name: 60px, role 37px
  caption: 42px
layout:
  side-margin: 90px
  mark: { y: 206px, size: 74px }
  title: { y: 590px, left }
  points: { y: [720, 930, 1140], tile: 92px, words-x: 226px }
  four-or-five-points: { one line each, 140px apart }
  portrait: { x: 210, y: 330, w: 660, h: 850, frame: 7px }
  speaker-window: { x: 90, y: 330, w: 900, h: 960 }
  question-box: { centre-y: 1300px }
  caption: { y: 1450px, 1505px under a box, 1575px at half and half }
moves:
  question-box: { grow from 18%, 0.34s, stays through a cut }
  blind: { 0.95s, slow-fast-slow, footage never moves }
  half: { stops at y 905px }
  tile: { grow from a dot, turn 135 degrees, 0.62s }
  words: { rise out of their line, 0.4s, lines 0.12s apart }
  dim: { earlier points to 55%, 0.35s }
  frame: { line draws 0.7s, picture rises 0.65s }
  underline: { 0.9s, about half a second after the quote lands }
  captions: hard swap
speaker: { as filmed, two sizes, hard cuts }
pacing: { list page: 12-13s, speaker: 4-14s, portrait: 3-10s }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/porcelain-list/) again and compare: every move in your video matches its clip there.
- The list title and the earlier points are the same every time the list comes back.
- Every name, date and quote has been checked against a source.
- No box or caption covers the eyes or mouth.
- The footage stays still while the black page covers it.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
