# Peach Handout video style

A calm explainer that works like a printed handout. The speaker talks to camera, then shrinks into a circle on the corner of a white sheet while the points appear one at a time. Serif part labels on a sky blue bar open each chapter, and boxed terms joined by arrows show the steps.

## At a glance

| | |
|---|---|
| **Good for** | Explaining a rule, a choice or a process step by step. YouTube videos from 5 to 12 minutes. |
| **Not good for** | Product demos with app screens, fast promos and brand films. |
| **Best audience** | Business viewers who want a clear answer from a person they can see. |
| **Pros** | Easy to follow, because points appear only as they are said. Everything but the face is made with free tools. |
| **Cons** | Leans on a speaker on camera (your own footage or an AI avatar) and is plain by design. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/peach-handout
```

Then open and look at every image in `styles/peach-handout/reference/` and pull a few frames from `styles/peach-handout/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/peach-handout/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (your face, a sheet, a part card or boxes). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the sheets and boxes timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. With no face at all, leave the circle out and keep the sheets |
| Sheets, boxes, labels and arrows | HTML canvas filmed in Chrome, starting from `kit/ph.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Inter and Noto Serif | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, your brand colours |

**General vibe:** use made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 85%, not 20%: roughly 55% full frame and 30% in the circle. If an AI presenter for that long costs too much, show more sheets without the circle and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up product called "Tansybrook". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words; keep the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 33 seconds, so it is much busier than a real video.

Copy the look, not the content: use my words, steps and figures, not ours.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the circle on the top edge of the sheet and the points below it.
- **Page.** Peach on the right, lilac in the middle, pale blue low on the left, blended very softly. Behind loose boxes, wash the page to nearly white and add a faint grid.
- **Presenter.** Full frame between sheets, eyes in the top half.
- **Footage.** Exactly as filmed: no colour change, no filter, no new background.
- **Sheet.** White, square corners, about 1500x860, with a soft shadow. No more than four lines on it.
- **Circle face.** About 430 to 480 px wide with a 12 px white edge, half on and half off the sheet.
- **Boxes and arrows.** Thin, square and white, joined by black arrows with one square corner.
- **Colours.** Peach `#FEDAC0`: right side of the page. Lilac `#E4DCF6`: middle of the page. Pale blue `#C8DDFF`: low left of the page. Sheet white `#FFFFFF`: sheets and boxes. Ink `#0A0A0C`: words, arrows and rules. Sky blue `#0C9FF5`: part labels. Number blue `#2F86FF`: list numbers and days. Tile blue `#B5ECFD`: square behind a number. Verdict red `#A3142B`: wrong or too slow. Verdict green `#138A34`: right or fixed. Red and green keep one job each: wrong and right.

### On-screen type (set in code)

- **Part label:** Noto Serif Bold, about 104 px. White on a sky blue bar.
- **Part title:** Inter Medium, about 96 px. Two short lines, left aligned.
- **Sheet title:** Inter Bold, about 74 px. Top left of the sheet.
- **List line:** Inter Medium, about 62 px. Blue number, near-black words.
- **Side remark:** Inter Medium Italic, about 50 px. At the foot of the sheet.
- **Boxed term:** Inter Bold, about 64 px. Centred in a thin grey box.
- **Verdict title:** Inter Bold, about 68 px. Red or green, like its box.
- **End label:** Noto Serif Bold, about 120 px. The product name on the sky bar.

## Shot types

1. **Presenter, full frame.** Talking to camera, as filmed. Every topic starts and ends here.
2. **Sheet and circle.** Points build up on a white sheet with the speaker on its corner.
3. **Part card.** A serif label, a short title and a huge pale number.
4. **Boxed steps.** Terms in thin boxes, joined by arrows that turn a corner.
5. **Verdict boxes.** The wrong way fades back when the right way lands.
6. **Plan sheet.** Days on the left, tasks on the right, the result under a rule.

## Motion and pacing

- **The speaker shrinks onto the sheet.** Start: The speaker fills the frame for about half a second. Shrink: The picture rounds off and shrinks into a circle on the sheet's corner in 0.8 s. Title: The sheet title fades up as the circle settles. Points: One numbered line at a time, as it is said, each fading up in about 0.55 s. Remark: A line in italics closes the sheet.
- **A part card opens the chapter.** Number: A huge pale serif number fades in on the right. Label: The sky blue bar opens from left to right in about 0.55 s. Title: Two short lines fade up under it, 0.2 s apart. Hold: It rests for about a second and a half, then cuts back to the speaker.
- **Boxed terms join up with arrows.** Box: A term fades up in a thin grey box. Arrow: A black arrow draws down, turns the corner and points at the next box in about 0.5 s. Wait: The time between two steps fades in beside its arrow. Problem: The slow wait is set in red with a short line under it.
- **The right way replaces the wrong way.** Wrong: A red box fades up with a cross on its edge. Right: A larger green box with a tick fades up under it. Fade: At the same time the red box drops to about 40% strength in 0.5 s.
- **One topic is picked from the list.** List: Three numbered tiles fade up, 0.45 s apart. Dim: The other two topics fade to about a quarter strength in 0.5 s. Underline: A blue line draws under the chosen one in about 0.8 s, fast then slow.
- **A plan adds up to a result.** Rows: Each day and its task fade up together. Rule: A thin black line draws across in about 0.55 s. Result: The old and new number of days fade up under it. Strike: A red line crosses out the old number in 0.4 s.
- **Cuts:** a soft dissolve of about a quarter of a second into a page, and a hard cut back to the speaker.
- **Presenter:** full frame for about 55% of the video, in the circle for about 30%. A sheet stays up for 20 to 35 seconds, a part card or a set of boxes for 5 to 10.

## Sound

- **Voice:** leads everything. Bring in each line, box and arrow as it is said.
- **Music (optional):** none, or very quiet.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Mark the parts, the lines for each sheet (four at most), the terms for each set of boxes, and any wrong way with its right way. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The sheets and boxes spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each line on the word it names.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no words behind the circle, no clipped words, no changed footage.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do say the point first, then let its line appear.
- Do keep the circle face on the edge of the sheet, half on and half off.
- Do keep the serif for the part label, its big number and the end label.
- Do keep boxes thin, square and white.
- Do go back to the full-frame speaker between sheets.
- Do give red and green one job each: wrong and right.
- Don't fill a sheet with more than four lines.
- Don't put words behind the circle.
- Don't round the corners of boxes or sheets.
- Don't bounce, shake or slowly drift the words.
- Don't add a filter or a background swap to the speaker.
- Don't use the bright peach page behind loose boxes. Wash it to nearly white first.
- Don't copy the example's words, numbers or name. Copy the look.

## Style values

```yaml
style: Peach Handout
format: 16:9   # all sizes below are at 1920x1080
page: { peach "#FEDAC0" right, lilac "#E4DCF6" middle, pale blue "#C8DDFF" low left, very soft blends }
pale-page: { the same page under 74% white, faint 96px grid }
presenter: { full frame, footage as filmed, no grade }
sheet: { "#FFFFFF", square corners, about 1500x860, soft shadow blur 42 at 22% }
circle-face: { diameter ~430 to 480px, white edge 12px, centred on the sheet's edge or corner, end card 600px }
part-card: { label bar "#0C9FF5", title left aligned at x 190, number ~1180px serif at 10% }
boxes: { white, square, edge "#C4C2C9" 4px, height 140px }
arrows: { "#0A0A0C", 6px, one square corner, open tip }
verdict: { edge 5px, icon tile 132px sitting on the left edge, cross "#C2182F" on "#F79AA6", tick "#14994A" on "#B4FA94", wrong box drops to 38% in 0.5s }
number-tile: { 112px square, "#B5ECFD", number "#0D93C6" }
underline: { "#1BA3DC", 8px, starts 6px before the words }
colours: { number: "#2F86FF", wrong: "#A3142B", right: "#138A34" }
type:
  main: Inter   # free, Google Fonts
  label: Noto Serif 700   # free, Google Fonts
  sheet: { title: 74px bold, lines: 58 to 62px medium, remark: 50px italic }
  topic list: 78px medium
  steps: { wait: 58px, note: 46px }
  verdict: { title: 68px bold, line: 54px }
  end line: 72px
  tracking: -1.8%   # serif label 0
motion:
  item-in: { fade 0.55s, settles 8px }
  shrink-to-circle: { 0.8s, ease in and out }
  label-open: { left to right, 0.55s }
  arrow-draw: { 0.5 to 0.6s, ease in and out }
  underline: { 0.8s, fast then slow }
  dim-others: { to 24%, 0.5s }
  to-page: { dissolve ~0.25s }
  back-to-speaker: hard cut
sound:
  voice: leads
  music: none, or very quiet
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/peach-handout/) again and compare: every move in your video matches its clip there.
- No word sits over the face or behind the circle.
- Every line starts on the word it stands for.
- Red means wrong and green means right, everywhere.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
