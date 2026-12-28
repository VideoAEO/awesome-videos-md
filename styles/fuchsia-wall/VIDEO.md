# Fuchsia Wall video style

A software explainer led by a talking face. A glowing fuchsia wall beside the speaker holds one thing at a time: a number, a list line or a set of icons. When there is something to show, the video cuts to the product, big and clean on white. Serif titles on deep plum and short flashes of light mark each new part.

## At a glance

| | |
|---|---|
| **Good for** | Explaining what a software product does and why it matters, in 3 to 10 minutes. |
| **Not good for** | Fast promos, brand films without a speaker, and physical products. |
| **Best audience** | Business buyers and users who want a person to walk them through it. |
| **Pros** | Feels personal and still shows the product clearly. Works with any brand colour, and everything but the face is made with free tools. |
| **Cons** | Leans on a speaker on camera (your own footage or an AI avatar) and needs clean product screens. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/fuchsia-wall
```

Then open and look at every image in `styles/fuchsia-wall/reference/` and pull a few frames from `styles/fuchsia-wall/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/fuchsia-wall/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (the wall, a product screen, a title or a dial). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the words and screens timed to it, and quiet music only if I want it and one soft swish on each light flash, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. With no face at all, let the wall fill the whole frame |
| Wall, words, dial, product screens and light flashes | HTML canvas filmed in Chrome, starting from `kit/fw.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Newsreader, Plus Jakarta Sans and Inter | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, presenter footage (1920x1080 or larger, or an AI avatar), and 2 to 4 screenshots of the product (at least 1920 px wide) if it shows your product | A logo |
| Thought leadership | The idea in one sentence, one or two figures with their source, and presenter footage as above | A logo |

**General vibe:** if I don't want to show my own product, draw simple made-up screens. Never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 65%, not 20%. If an AI presenter for that long costs too much, use more product screens and plum scenes and say what the video loses.

**Does not make:** product demo without a speaker, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up support inbox called "Quillmere". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the words, screens and icons; keep the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 34 seconds, so it is much busier than a real video.

Copy the look, not the content: use my words, screens and figures, not our messages and names.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the wall below the face and stack the product screens.
- **Presenter.** On the left with the wall on the right, or on the right for a chapter title. Cut between a medium and a close crop.
- **Footage.** Exactly as filmed: no colour change, no filter, no dark corners. Nothing covers the face.
- **Wall.** A panel beside the footage, bright near the speaker and falling into shadow at the far edge, with a soft light pool at the bottom.
- **Product.** White screens on a pale wash. Fill the frame with the part being talked about.
- **Colours.** Fuchsia `#C21FA8`: the bright part of the wall. Wall middle `#92188B`: the main colour of the wall. Wall edge `#560B5E`: where the wall falls into shadow. Deep plum `#2A0440`: behind titles, dials and the end card. Orchid `#E9A3E6`: the light pool on the wall. Pointer violet `#9B3BEF`: the mouse pointer, and words as they are typed. Screen wash `#FBEFFA`: the pale edge around product screens. White `#FFFFFF`: product screens and words on colour. Ink `#1D1526`: text in the product. Sent green `#1E9E6A`: one job only: done. Swap fuchsia and plum for my brand colour and a very dark shade of it.

### On-screen type (set in code)

- **Chapter title:** Newsreader SemiBold, about 136 px. White, three short lines on the left half.
- **Big number:** Plus Jakarta Sans SemiBold, about 226 px. White with a soft glow, small unit beside it.
- **List line:** Plus Jakarta Sans SemiBold, about 47 px. White, numbered, one bright line at a time.
- **Dial label:** Plus Jakarta Sans SemiBold, about 124 px on top, 77 px at the sides. White, dim when it is not its turn.
- **Product text:** Inter, about 30 to 65 px in close shots. Ink on white, grey for small details.
- **End card:** Newsreader SemiBold, about 210 px, tagline about 46 px. White name, tagline on a thin fuchsia line.

## Shot types

1. **Speaker and list.** The speaker on the left, one numbered line on the wall, the next one waiting under it.
2. **Speaker and number.** One figure, very large, alone on the wall.
3. **Chapter title.** The speaker on the right, a stacked serif title on plum at the left, and one glass card.
4. **Product close-up.** One part of the screen, large enough to read on a phone.
5. **Speaker and icon tiles.** Frosted tiles in two rows, one icon each.
6. **Dial on plum.** No face. One word at the top of a dial, its neighbours dim.

## Motion and pacing

- **A list that rolls one line at a time.** Flash: A bloom of coloured light covers the cut into the shot, about 0.35 s in all. Line: One line is bright. The next waits below it at about a third of the strength. Roll: The list moves up one step in about 0.4 s, on the word it names. Cut: A hard cut to a closer camera in the middle keeps a long shot alive.
- **A number counts up on the wall.** Rise: The figure comes up from below in about 0.3 s. Count: It runs to its value in about 1.3 s, fast first, then slowing down. Glow: A soft light sits behind the digits, so they look lit. Swap: The first figure rolls up and dims while the next one rolls in below it.
- **A serif title opens each chapter.** Flash: The same bloom of light, the clearest sign of a new part. Words: The title wipes in left to right with a slight blur, about 0.5 s for each word. Plum: A plum fade comes in from the left edge so the title reads. It stops well before the face. Card: One glass card rises under the title and changes once, showing what the chapter is about. Out: Everything leaves together in about 0.4 s.
- **The product, cut like a film.** Build: Parts of the screen fade in about 0.1 s apart. Cut: Hard cuts between the whole window and one part at a bit over twice the size. Hold: Each view stays 1 to 3 seconds, with a very slow drift. Click: A violet dot glides in as the pointer, and one soft ripple spreads from each click. Type: New words appear in violet, then turn dark. Line: A fuchsia line runs round the box that is being filled in.
- **Icon tiles drift, then fold into one.** In: Frosted tiles arrive in two rows, over about a second. Drift: The rows slide slowly in opposite directions. Fold: The icons fade and the tiles slide together into one white tile, in about 0.6 s.
- **A dial turns through the steps.** Sink: Plum rises from the bottom and takes over the shot in about 0.6 s. Turn: The dial moves one step in about 0.5 s, then waits. Light: The step at the top is large and white. The ones beside it are small and dim. Glow: A soft fuchsia light waits at the top, so each word lights up as it arrives.
- **Cuts:** hard cuts. Keep the light flash for the start of a new section.
- **Presenter:** on screen for about 65% of the video. Product trips last 15 to 30 seconds, then come back.

## Sound

- **Voice:** leads everything. Bring in each number, line or screen as it is said.
- **Music (optional):** one quiet bed, about 25 dB under the voice, with no drops or builds.
- **Sound effects:** one soft, high swish on each light flash. Nothing on hard cuts, clicks or numbers.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is on screen. Mark the chapters, the one number or list for each wall, and the product screen for each trip. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The wall, words and screens spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each move from the closest page in `kit/`. Start each number, line and click on the word it names.
8. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice, music and swishes.
9. **Check** a frame every half second: nothing over the face, no clipped words, no tinted footage.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the wall for one thing at a time: a number, a list or icons.
- Do leave the next list line faintly visible, so people know more is coming.
- Do fill the frame with the part of the product you are talking about.
- Do save the flash of light for a new section.
- Do keep every title and panel clear of the face.
- Do go back to the speaker after each product trip.
- Don't put paragraphs on the wall. Aim for six words or fewer.
- Don't show the whole product window for long. Nobody can read it on a phone.
- Don't use the serif for lists or product text.
- Don't add another accent colour. Fuchsia and violet are enough.
- Don't add a filter or a vignette to the speaker.
- Don't put a sound on every cut.
- Don't copy the example's words, screens or name. Copy the look.

## Style values

```yaml
style: Fuchsia Wall
format: 16:9   # all sizes below are at 1920x1080
presenter: { medium and close camera, hard cuts between them, footage as filmed }
wall:
  position: right side, from about 55% of the width
  fill: "#B62BAA" to "#92188B" to "#560B5E", with a soft "#E9A3E6" light pool
  content: one number, one list line or two rows of tiles
chapter: { speaker on the right, title and one glass card on the left, plum fade from the left edge to ~52% }
plum: { stage: "#2A0440", lift: "#34074F" }
type:
  title: Newsreader 600   # free, Google Fonts
  main: Plus Jakarta Sans 600   # free, Google Fonts
  product: Inter   # free, Google Fonts
  sizes: { title: ~136px, number: ~226px, list: ~47px, dial: ~124px, end name: ~210px }
product:
  page: "#FFFFFF" on a wash of "#FBEFFA" to "#EADCF5"
  ink: "#1D1526", grey: "#7B7386", lines: "#E6E1EC"
  pointer: "#9B3BEF", done: "#1E9E6A"
  close-up: about 2.2x the full window
motion:
  light-flash: { ~0.35s, colour bloom, about 2 near-white frames, colour clears }
  list-roll: { 0.4s, next line at ~35% }
  number: { rise 0.3s, count 1.3s, slows at the end }
  title-words: { left-to-right wipe, slight blur, ~0.5s each, out 0.4s }
  product-parts: { fade in, 0.1s apart }
  product-views: { 1 to 3s each, hard cuts, slow drift }
  pointer: { violet dot with a white rim, one ripple on click }
  dial-turn: { 0.5s, then hold }
end-card: { plum, serif name, tagline typed above a thin fuchsia line }
sound:
  voice: leads
  music: { one quiet bed, about 25dB under the voice }
  sfx: { one soft high swish on each light flash, nothing else }
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/fuchsia-wall/) again and compare: every move in your video matches its clip there.
- No word, wall or card covers the face.
- The wall never holds more than one idea.
- Every product shot can be read on a phone.
- Light flashes appear only at new sections.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
