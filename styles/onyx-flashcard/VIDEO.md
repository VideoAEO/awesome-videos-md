# Onyx Flashcard video style

A calm teaching style built around a talking face. Two or three big plain words land on the speaker's chest, the wrong idea gets struck out in red and the right one appears below. When a point needs a picture, the video cuts to white icon flashcards on black, or to marker notes on paper with everything dimmed except one line.

## At a glance

| | |
|---|---|
| **Good for** | Teaching one idea or method, and correcting a common belief. YouTube videos from 5 to 12 minutes. |
| **Not good for** | Product demos with app screens, fast promos and brand films. |
| **Best audience** | Viewers who want to learn something from a person they can see. |
| **Pros** | Easy to follow, because only one phrase, card or line is ever lit. Everything but the face is made with free tools. |
| **Cons** | Leans on a speaker on camera (your own footage or an AI avatar) and a script with clear points. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/onyx-flashcard
```

Then open and look at every image in `styles/onyx-flashcard/reference/` and pull a few frames from `styles/onyx-flashcard/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/onyx-flashcard/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (a phrase, a list, cards or paper). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the words and cards timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. With no face at all, put the phrases and lists on the black stage |
| Cards, words, marker notes and film burn | HTML canvas filmed in Chrome, starting from `kit/of.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Plus Jakarta Sans, DM Sans and Nanum Pen Script | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | A logo, short clips of the topic |
| Thought leadership | The idea in one sentence, the belief it corrects, two or three examples, and presenter footage as above | A logo |

**General vibe:** use made-up examples. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 65%, not 20%. If an AI presenter for that long costs too much, use more cards and paper and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up quoting tool called "Pellbrook". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words and icons; keep the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 34 seconds, so it is much busier than a real video.

Copy the look, not the content: use my words, icons and figures, not our quotes, houses and prices.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, keep the phrase on the chest and put lists below the face.
- **Presenter.** Full frame, eyes in the top half, with a plain top for the words to sit on. A slow push-in of about 5% is fine.
- **Footage.** Exactly as filmed: no colour change, no filter, no dark corners. Only the letters get a soft shadow.
- **Black stage.** Pure black with faint dots on a 46 px grid.
- **Flashcards.** White, 250x336, corners of 7 px, one solid black icon or a number.
- **Paper.** Warm grey-pink with soft creases and marker writing.
- **Colours.** Stage black `#000000`: behind the flashcards. Card white `#FFFFFF`: cards and most words. Card shade `#E9E9EA`: the soft shading on a card. Icon black `#0B0B0C`: icons on the cards. Right green `#1CCB8E`: ticks and the good word. Wrong red `#D8343F`: strike lines and crosses. Key pink `#D43A86`: the key idea in a sentence. Amber `#FFB82E`: a question or a promise. Paper `#D9CECD`: marker scenes. Marker ink `#231F22`: handwriting. Only one short phrase takes a colour at a time.

### On-screen type (set in code)

- **Phrase on the chest:** Plus Jakarta Sans SemiBold, about 150 px. White, soft shadow, low in the frame.
- **List title:** Plus Jakarta Sans SemiBold, about 76 px. White, last word in green or red.
- **List line:** Plus Jakarta Sans SemiBold, about 57 px. White, with a tick or a cross.
- **Card label:** Plus Jakarta Sans Bold, about 50 px. White, one to three words.
- **Quiet line on black:** DM Sans Regular, about 60 px. White, key words pink.
- **Marker note:** Nanum Pen Script, about 120 px. Dark ink on paper, red for the ring.
- **Line beside a card:** Plus Jakarta Sans SemiBold, about 96 px. White, key words in green.
- **End card:** Plus Jakarta Sans Bold, about 168 px, tagline 66 px. White name, tagline ends in amber.

## Shot types

1. **Presenter and list.** The frame slides over so the empty side has room for a short list.
2. **Marker under a spotlight.** Handwritten sums on paper, all dimmed but one line, with a note beside it.
3. **Steps in a brace.** Three cards with arrows, closed by a brace and a name.
4. **Phrase on the chest.** Two or three big words, struck out and answered.
5. **Flipped card.** One flashcard turned over in front of its dimmed neighbours.
6. **Quiet line on black.** Small text on the left, one sheet on the right, one colour.

## Motion and pacing

- **The frame slides to make room for a list.** Slide: The picture zooms in a little and moves the speaker to one side in about 0.6 s. Room: The list sits beside the speaker, clear of the face, with a soft shadow behind each letter. Title: Two short lines sweep in, the last word in colour. Lines: Each tick grows while its letters arrive small, spread out and leaning, then settle in about 0.5 s. Fix: The last line starts with a red cross and is swapped for a green tick.
- **A spotlight picks one line on paper.** Write: The marker words appear left to right, as if written. Ring: A red marker ring goes round the gap in about 0.4 s. Dim: The page dims in about 0.55 s and leaves a soft bright pool on one line. Note: A short white line points out of the pool, then a two-line white note types in beside it.
- **Steps close into a brace.** Step: A label and a card fade in together, in about 0.5 s. Arrow: A small grey arrow slides in and points to the next card. Level: The three cards shrink and line up in about 0.75 s. Name: A brace closes the row and the name of the idea sweeps in beside it.
- **A phrase is struck out on the chest.** In: The phrase fades up from left to right in about 0.4 s. Hold: It stays for about a second while it is said. Strike: A flat red line crosses it in about 0.4 s. Answer: The right phrase sweeps in below, key word in green.
- **One flashcard comes forward and flips.** Deal: White cards fade in one by one with a short rise, about 0.3 s apart. Forward: One card grows to almost twice its size in 0.7 s while the rest dim and blur, and later fade almost to black. Flip: It turns over once in about 0.75 s. Settle: It rests at a slight lean and the line it stands for sweeps in.
- **A film burn drops into black.** Burn: Orange, pink and yellow light floods the shot and goes white in about 0.25 s. Fade: A red and blue film edge fades to black in about 0.3 s. Line: One quiet line fades up, then the next types in with its key words in pink. Mark: The same pink marks the matching lines on the sheet.
- **Cuts:** hard cuts. Keep the film burn for a real change of scene.
- **Presenter:** on screen for about 65% of the video. Trips to cards or paper last up to about 25 seconds, then come back.

## Sound

- **Voice:** leads everything. Bring in each phrase, card or line as it is said.
- **Music (optional):** very quiet, mostly under the first minute, then fade it out.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Mark the two or three words for each chest phrase, the wrong idea and its answer, the icon for each card, and any sum for the paper. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The cards and words spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each phrase on the word it names.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
9. **Check** a frame every half second: nothing over the face, no clipped words, no dimmed footage.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do put the phrase on the chest, never on the face.
- Do give colour one job each: green for right, red for wrong, pink for the key idea.
- Do say the wrong idea first, strike it out, then show the right one.
- Do keep one idea on each card: an icon, a number or a short sum.
- Do on paper and card scenes, dim everything except the part you are talking about.
- Do go back to the speaker as soon as the point is made.
- Don't put a whole sentence on the chest. Two or three words.
- Don't bounce or shake the cards. They rise a little, then hold still.
- Don't colour more than one short phrase at a time.
- Don't add a filter or a vignette to the speaker.
- Don't use a film burn on every cut. Save it for a real change of scene.
- Don't copy the example's words, icons or name. Copy the look.

## Style values

```yaml
style: Onyx Flashcard
format: 16:9   # all sizes below are at 1920x1080
end-card: { over the presenter, name 168px bold, tagline 66px, last words amber }
filmed clips: { about 5% of the time, 5 to 10s, hard cuts }
presenter: { full frame, slow push-in of about 5%, footage as filmed }
chest-phrase: { 2 to 3 words, baseline ~812px, second line ~975px, strong soft shadow behind the letters, no box }
side-list: { zoom 1.3, speaker at ~32% of the width, list from ~59% of the width, no dimming on the footage }
black-stage: { bg: "#000000", dots: 1.6px every 46px, white at ~13% }
flashcards:
  size: 250x336, radius: 7px, fill: "#FFFFFF" with "#E9E9EA" shading
  icon: solid "#0B0B0C", about 40% of the width
  others when one is picked: { dim 55%, then 96% once the answer shows, blur 5px }
paper: { "#D9CECD", soft creases, darker corners, ink "#231F22", red "#D3323C", dimmed 60% around the spotlight }
colours: { right: "#1CCB8E", wrong: "#D8343F" ("#FF4A55" for small crosses on footage), key: "#D43A86", ask: "#FFB82E" }
type:
  main: Plus Jakarta Sans   # free, Google Fonts
  quiet line: DM Sans 400, ~60px   # free, Google Fonts
  marker: Nanum Pen Script   # free, Google Fonts
  chest: { weight: 600, size: ~150px, tracking: -2% }
  list: { title: 76px, lines: 57px }
motion:
  phrase-in: { left-to-right fade, 0.42s }
  strike: { height: 15px, 0.42s }
  letters-in: { 0.028s apart, 0.3s each, start at 72% size, leaning, spread out }
  frame-slide: { 0.6s, ease in and out }
  card-in: { fade + rise 34px, 0.34s, 0.28s apart }
  card-forward: { 1.86x, 0.7s }
  card-flip: { one half turn, 0.75s, rests at -5 degrees }
  spotlight: { 0.55s, soft edge }
  marker-ring: { 0.42s, a little over one turn }
  film-burn: { to white 0.25s, to black 0.3s }
sound:
  voice: leads
  music: very low, mostly under the opening
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/onyx-flashcard/) again and compare: every move in your video matches its clip there.
- No word or card covers the face.
- Every phrase starts on the word it stands for.
- Green, red, pink and amber each keep one job.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
