# Maple Tabletop video style

A presenter talks at a desk, then the camera looks straight down at a warm maple table where the point gets acted out: coins are dealt and sorted, a marker cuts up a price, a printed page gets one sentence highlighted, a cut-paper dial swings. Everything looks like a real object under a soft lamp. The table, props and pens are 3D models, so nobody has to film them.

## At a glance

| | |
|---|---|
| **Good for** | Explaining money, prices, systems and why something works the way it does. YouTube videos from 6 to 20 minutes, with one speaker. |
| **Not good for** | App demos, short promos and anything that needs a lot of screens. |
| **Best audience** | Curious viewers who like to see an idea acted out with real objects. |
| **Pros** | Easy to follow, because every number becomes something you can count. Looks hand-made. No image credits to buy. |
| **Cons** | The 3D table takes hours of computer time to render, unless you film a real one. Needs a speaker on camera (your own footage or an AI avatar). |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/maple-tabletop
```

Then open and look at every image in `styles/maple-tabletop/reference/` and pull a few frames from `styles/maple-tabletop/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/maple-tabletop/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 30%, about 60% recommended, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what happens on the table. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the table shots timed to it, and quiet music under it (no added sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself at a desk or table on a phone |
| Table, props, pens, chalkboard | Blender run from Python, starting from `kit/mt.py` | Required, free. Or film your own hands at a real table from straight above |
| Marker and chalk lettering | Python with Pillow and scikit-image, starting from `kit/ink.py` | Required, free. Not needed if you film real handwriting |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Patrick Hand SC and Source Serif 4 | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, the real numbers behind it, and presenter footage (1920x1080 or larger, or an AI avatar) | A real article or report to highlight, a photo of the product |
| Thought leadership | The idea in one sentence, two or three examples, and presenter footage as above | A logo |

**General vibe:** never show made-up figures as if they were real ones about my product.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 60%. If an AI presenter for that long costs too much, use more table shots and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up candle maker called "Tallowby". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the table, props, pens and lettering | Start from this code. Change the objects, words and layouts; keep the light, the wood and the timing |

If the key frames, the video and the style's page ever differ, go by the page. The video packs every move into 37 seconds, so it is faster than a real video.

Copy the look, not the content: use my objects and my words, not our candle, coins and prices.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, keep the camera straight above and stack the props in one column.
- **Table.** Maple butcher block filling the whole frame. One soft lamp from the upper left, soft shadows to the lower right.
- **Props.** Real-looking and simple: coins, cards, paper, pens, one main object. Nothing shiny and digital.
- **Presenter.** Footage exactly as filmed: no colour change, no dark corners. A wooden desk edge can go across the bottom, with one prop on it.
- **Colours.** Maple `#E1964F`: the table, in every prop shot. Maple shade `#B8723A`: darker strips and corners. Paper `#F3F4EB`: sheets, cards and labels. Marker black `#18181C`: lettering, outlines, hatching. Marker red `#C8162C`: amounts, warnings, circles. Marker blue `#183AB0`: a second side or group. Highlighter `#E2FF26`: one or two lines on a printed page. Slate `#2C302E`: the chalkboard. Brass `#D9A441`: coins and small metal parts. Petrol `#1F6E8C`: the main object (use your brand colour).

### On-screen type

- **Label card:** Patrick Hand SC, about 85 px. One ink per card, with a thick painted border in the same colour.
- **Big number:** Patrick Hand SC, 130 to 150 px. Black, underlined once.
- **Amounts:** Patrick Hand SC, about 90 px. Red, written after the black labels.
- **Chalk:** Patrick Hand SC, 60 to 100 px. White words, yellow numbers, blue drawings.
- **Printed page:** Source Serif 4, about 45 px after the push-in. Dark grey on paper, never animated.
- Marker letters are written stroke by stroke. Once written, a word never moves on its paper.

## Shot types

1. **Prop on the desk.** The presenter behind a wooden desk edge, with the object the story is about right in front of the camera.
2. **Things you can count.** Straight down on the table: coins sorted under hand-lettered cards.
3. **Marker on paper.** A printed drawing gets cut up, hatched and labelled with a marker.
4. **Chalkboard.** The presenter beside a wood-framed board with one simple chalk chart.
5. **Highlighted page.** A close-up of a printed page with one sentence picked out in yellow.
6. **Cut-paper dial.** Flat paper shapes that move, with price cards that make the needle swing.

## Motion and pacing

- **A prop lands on the desk.** Object: Slides in along the desk in about half a second and stops dead. Price card: Slides in from the other side a moment later and turns to face the camera. Light: The desk and props carry the same light as the room behind them. Place: Low in the frame, in front of the presenter, never over the face.
- **Coins get dealt, then sorted.** Deal: One coin about every 0.3 s. By hand it is about one card every half second. Landing: Each piece slides in, slows down and settles a few degrees off straight. Sort: The same pieces move to labelled cards, so the viewer sees the total split up. Shadow: Softens as a piece lifts and tightens as it lands.
- **A marker cuts up the price.** Number: The total goes on first, with one underline. Cut: Straight lines divide the drawing, then the biggest part gets hatched. Speed: About 4 or 5 letters a second by hand. Ours is about twice as fast. Second pen: Black does the labels. A red pen comes in after it for the amounts and one circle.
- **A chalk chart beside the face.** Board: Stays still at one side while the presenter talks. Start: The title is already there, so the shot makes sense from the first frame. Build: One word, one shape, one number, then the next column. Chalk: Grainy lines with a faint smudge round them. White, yellow and blue only.
- **Push in and highlight.** Pages: Two loose sheets land first, then the page that matters on top. Push: The camera drops to the paragraph in just under half a second. Highlight: One slow swipe per line: about 1.8 s by hand, about 1 s in ours. Between lines: The pen lifts and is back at the left edge in about 0.4 s.
- **A paper dial reacts.** Build: The dial, three labels, the needle and a brass pin slide in one by one. Card: Each new price lands on top of the last one. Swing: The needle answers 0.3 s later, overshoots a little and settles in under a second. Finish: The last card brings it back to the middle.
- **Cuts:** hard cuts only, about one every 3 seconds counting jump cuts. Table shots last 1 to 9 seconds.
- **Time split:** presenter about 60%, table about 25%, chalkboard about 8%, photos on a white grid page about 6%.

## Sound

- **Voice:** close and dry. It leads everything. A prop lands as its name is said.
- **Music:** one soft bed under the whole video, about 13 dB below the voice.
- **Sound effects:** none added.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what happens on the table. Turn each number into something you can count. Pick one main object. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The table shots spend no credits, but tell me how long they will take to render. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Build** each table shot from the closest file in `kit/`. Start each move on the word it shows.
8. **Render.** Test at half size first. `mt.run()` only draws the parts of the frame that change, which saves hours.
9. **Join** with ffmpeg, add the voice and the music.
10. **Check** a frame every half second: nothing over the face, no paper poking through another sheet, no shaking words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do show every number as something you can count: coins, cards, boxes.
- Do film or render the table from straight above, with one soft light from the upper left.
- Do let pieces land a few degrees off straight. Perfect rows look fake.
- Do use one ink per card. Save red for the thing to notice.
- Do go back to the presenter as soon as the point is made.
- Do use real pages as proof, with one sentence highlighted.
- Don't put typed titles, icons or app screens on the table. If it is not paper, wood or an object, leave it out.
- Don't move a word once it is written.
- Don't crowd the table. One idea and a lot of bare wood.
- Don't highlight more than two lines on a page.
- Don't cover the face with a prop or the board.
- Don't copy the example's objects, words or name. Copy the look.

## Style values

```yaml
style: Maple Tabletop
format: 16:9, 25 fps   # sizes below are at 1920x1080
table:
  surface: maple butcher block, strips about 65px high, running left to right
  colours: { light: "#ECB070", mid: "#D69252", dark: "#BA743C" }
  camera: straight down, long lens, no tilt
  light: { one soft key from the upper left, warm "#FFF2E0", weak warm fill from the right }
  shadows: soft, falling to the lower right
presenter: { behind a desk edge at 76% of the height, footage as filmed }
paper: { colour: "#F3F4EB", thickness: 1px, corners lifted slightly }
label-card: { height: 120-135px, border: 18-20px painted in the ink colour, tilt: 1-6 degrees }
inks: { black: "#18181C", red: "#C8162C", blue: "#183AB0", highlighter: "#E2FF26" }
chalk: { white: "#ECECE4", yellow: "#F6C454", blue: "#78CCDE", on slate "#2C302E" }
type:
  lettering: Patrick Hand SC   # free, Google Fonts, or your own handwriting
  printed pages: Source Serif 4   # free, Google Fonts
motion:
  slide-in: { time: 0.35-0.5s, ease-out, no bounce, last few degrees of turn as it lands }
  deal: { one piece every 0.3s, by hand 0.5s }
  write: { by hand 4-5 letters a second, short example about 9 }
  highlight: { 1-1.8s a line, 0.4s between lines }
  push-in: { about 2x, 0.45s }
  needle: { starts 0.3s after the card, settles in 0.9s }
  cuts: hard cuts only
pacing: { table shot: 1-9s, presenter: 1-20s, cut every ~3s }
sound:
  voice: close and dry, leads
  music: soft bed, about 13 dB under the voice
  sfx: none added
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/maple-tabletop/) again and compare: the moves in your video match its clips in speed and feel, with your own objects.
- No prop, board or word covers the face.
- Every prop lands on the word it stands for.
- Shadows fall the same way in every table shot.
- The amounts on the table add up to the total.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
