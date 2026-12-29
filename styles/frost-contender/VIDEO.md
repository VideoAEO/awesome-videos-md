# Frost Contender video style

A vertical short that turns a test into a contest. Each option is an ice-blue pixel character that builds itself from little squares, with a faint giant number behind it, a name and one line. A speaker tells the story in between, in full frame and in half-and-half shots. A score page shows who won. Voice led, with soft plucked music.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 40 seconds to 3 minutes that test or compare three to five options. |
| **Not good for** | App demos, customer stories and serious news. |
| **Best audience** | Business viewers on a phone who like to see who wins. |
| **Pros** | A dry comparison becomes a contest people watch to the end. The characters are drawn in code, so there are no image credits to buy. |
| **Cons** | Needs a real test with real scores, and one clear habit for each option. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/frost-contender
```

Then open and look at every image in `styles/frost-contender/examples/keyframes/` and pull a few frames from `styles/frost-contender/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/frost-contender/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my contenders and their scores, and beside each line write which character, page or split shot is on screen. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the characters, pages and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Characters, pages and chart | HTML canvas filmed in Chrome, starting from `kit/fc.js` and `kit/cast.js` | Required, free |
| Scenes in the lower half | **Blender** as a Python module, starting from `kit/footage.py` | Your own phone clips |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone. Or leave the speaker out and put the statements on the slate page |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Libre Caslon Condensed and Fira Sans | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | Three to five options I tested, the score of each, and how the test was run | Footage of a person talking (1920x1080 or larger, or an AI avatar), one or two clips for the lower half, a logo |

**General vibe:** playful, but fair. Give each option one habit and draw that habit. The scores must be mine, with how I got them on screen or in the voice. If I only want to see the look, use made-up numbers and say so.

**How much face:** recommend about half the video. Come back to the speaker after every one or two contenders.

**Does not make:** product demo, promo, testimonial, long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style: "The Follow-Up Cup", a made-up contest between four follow-up emails, by a made-up helper called "Thistlepost". The numbers are invented. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (43 s, 9:16, music only) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the characters, words, scores and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: draw new characters for my options. Do not reuse the bell, the book, the star, the snail, the trophy or their lines.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the speaker on the left and the lower scene on the right, and keep the four score columns.
- **Characters.** Pixel art with hard edges, never smoothed. One white outline, three shades of ice, deep teal for eyes and mouth. Hands and props are separate parts that tilt and bob.
- **Speaker.** Exactly as filmed: no colour change, no dark corners. Crops of 100%, 124% and 132%, with hard cuts between them.
- **Words over the speaker.** White words sit on the pixel floor, never straight on a pale shirt.
- **Bottom fifth.** Keep it free of words. Apps put their buttons there.

- **Night slate** `#041C1F`: top of the page.
- **Mid slate** `#1F393F`: middle of the page.
- **Mist slate** `#3F4F57`: bottom of the page.
- **Frost white** `#F1FEFF`: faces, outlines, flying squares.
- **Ice** `#92D5E4`: main colour of each character, score blocks.
- **Pool blue** `#5CBDD0`: shaded sides.
- **Deep teal** `#0FA0B4`: eyes, mouths and trim.
- **Chart black** `#0D1112`: the one chart page.

### On-screen type (set in code)

- **Big number behind:** Fira Sans ExtraBold, 780 px. Two digits, about 15% strong, partly hidden by the character.
- **Big statement:** Libre Caslon Condensed Bold, 190 px. One or two words over the pixel floor.
- **Line under a statement:** Fira Sans SemiBold, 52 px. White, adds the detail.
- **Story line:** Libre Caslon Condensed Bold, 92-108 px. One short sentence, white or pale ice.
- **Contender's name:** Fira Sans ExtraBold, 88 px. Capitals, under the character.
- **Contender's line:** Libre Caslon Condensed Bold, 62 px. In quote marks, pale ice, typed on.
- **Score:** Fira Sans ExtraBold, 84 px. Counts up with the blocks.
- **Caption on a split shot:** Fira Sans SemiBold, 50 px. Dark on a white box with stepped corners.

## Shot types

1. **Half and half.** The speaker on top, a real-looking scene below, with a thin white line between.
2. **The pixel floor.** Slate squares climb over the speaker's chest and make a stage for the cast.
3. **The contender.** One character in the middle, a huge faint number behind, a name and one line.
4. **The big statement.** A closer crop of the speaker, with one or two large words underneath.
5. **The turning point.** One chart on near-black. A white label says what happened.
6. **The score page.** Each contender stands on its own score. The winner stays lit.

## Motion and pacing

Nothing slides in. Things are built from small squares, or they fall apart into them. Speaker shots join on hard cuts.

- **Half and half.** Cut: The split arrives on a hard cut and leaves on one. Top: The speaker is cropped closer, so the face stays large. Bottom: A slow push over one scene. Hold it for 3 to 5 s. Caption: Add one short line in a white box.
- **The flood.** Start: One small message appears on the chest. Grow: Each one grows towards you and drifts off the edge. Build: About 20 arrive in 2 s, faster and faster. Clear: The face is never covered.
- **From leads to characters.** Floor: Slate squares climb over the chest in 0.7 s. Count: The number runs from 0 to 100 in about a second while 100 squares land. Divide: The squares regroup into four. Turn: Each group becomes a character, one every 0.17 s.
- **The character builds itself.** Squares: White squares pop up in random order and close into a shape, in 0.6 s. Light: Rays burst out of the shape for about 1 s while the colours come through. Words: The number, then the name, appear grain by grain. Act: The character keeps doing its job: a nudger, for example, taps you on the shoulder.
- **One falls apart into the next.** Break: The first character turns white and splits into squares. Fly: The squares cross over, in just under a second. Rebuild: They land as the next character. Number: The old number and name fade first, so two never overlap.
- **The line that changes course.** Draw: The line climbs in small steps, like the characters' edges. Stop: It goes flat, and a white label drops from the line. Restart: Send the character along the end of the line. Hold: The final number stays up for the last second.
- **The score page.** Cast: All four characters build in a row, 0.14 s apart. Stack: One block for each reply. The characters ride up as the blocks land. Dim: The others drop to 30% in half a second. Win: The winner's blocks turn white and it jumps for joy.
- **Pacing:** the speaker for about half, contender pages for about a third, one chart for a few seconds. A cut about every 5 seconds.

## Sound

- **Voice:** leads everything. Start each move on the word that needs it.
- **Music:** soft plucked notes, 18 dB or more quieter than the voice. `sounds/music.m4a` is ready to use.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my contenders and scores first. Give each one a short name, one habit and one line it would say. Then two columns: what the speaker says, and what is on screen. Every spoken number must match the score page. Keep the winner for the end. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The characters, pages and Blender scenes spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit. Show every character big.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Cast.** Draw each contender in `kit/cast.js`: a body, hands and one prop. Then put names, lines and scores into `NAME`, `SAY` and `SCORE` in `kit/fc.js`, and the chart's numbers into `DAILY`.
8. **Build** each move from `kit/fc.js`, each page on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice and music.
10. **Check** a frame every half second: nothing over the eyes or mouth, no white words on a pale shirt, no clipped words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give each option one clear habit, and draw that habit.
- Do keep the cast to three to five characters.
- Do use the same faint number, name and line on every contender page.
- Do come back to the speaker between pages.
- Do save the scores for the end.
- Do leave the bottom fifth of the frame free of words, where apps put their buttons. Passing messages may cross it.
- Don't add a second bright colour to the characters.
- Don't slide or fade a character in. Build it from squares.
- Don't cover the speaker's face with messages or blocks.
- Don't name real rivals as the losers without proof.
- Don't use made-up numbers in a real video. Say where yours come from.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Frost Contender
format: 9:16, 1080 x 1920, 25 fps
colour:
  page: { top: "#041C1F", middle: "#1F393F", bottom: "#3F4F57" }   # plus faint moving squares and fine grain
  frost-white: "#F1FEFF"
  ice: "#92D5E4"
  shade: "#5CBDD0"
  detail: "#0FA0B4"
  number-behind: "rgba(190,232,238,.15)"
  contender-line: "#B9ECF4"
  chart-page: "#0D1112"
type:
  story: Libre Caslon Condensed Bold   # free, Google Fonts
  facts: Fira Sans                     # free, Google Fonts
  number-behind: 780px
  statement: 190px
  under-statement: 52px
  story-line: 92-108px
  name: 88px capitals
  contender-line: 62px
  score: 84px
  caption: 50px
characters:
  art-pixel: 9px at full size          # never smooth the edges
  size: about 480px wide, 190px in a row
  outline: 1 art pixel, frost white
  parts: { body, hands, one prop }     # each part tilts or bobs by itself
layout:
  mark: { x: 90px, y: 150-210px }
  character-centre: { x: 540px, y: 800px }
  name: { y: 1240px }
  contender-line: { y: 1336px }
  split: { top: 956px, line: 8px white, bottom: 956px }
  pixel-floor: { starts: 1110-1200px, square: 36px }
  score-floor: { y: 1290px, block: 168 x 48px, one per point }   # over 12 points: one block = 5 or 10 points, and print the real number
  no-words: below 1550px               # passing messages may cross it
  split-caption: just under the white line, y 1068px
moves:
  build: { squares in random order 0.6s, colour 0.5s, light burst 1.1s }
  swap: { squares cross over, 0.95s }
  words: { grain by grain, 0.4-0.7s }
  typed-line: 34 letters a second
  floor: 0.7s
  storm: { 20 messages in 2s, each grows towards the viewer }
  score: { one block every 0.19s, others dim to 30% in 0.5s }
speaker: { as filmed, crops: [100%, 124%, 132% in the split], hard cuts only }
pacing: { speaker: about half, contender pages: about 30%, cut every 5s on average }
sound:
  voice: leads all the way
  music: soft plucked notes, 18dB or more under the voice
  sfx: none
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/frost-contender/) again and compare: every move in your video matches its clip there.
- Every number said or written matches the score page, and it is clear where it comes from.
- The number of blocks in each column equals its score.
- No message, block or mark covers the eyes or mouth.
- Each character can be told apart when it is 190 px wide.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
