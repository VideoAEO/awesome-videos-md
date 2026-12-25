# Glow Marker video style

A teaching style on a pure black stage. A presenter talks in the middle while glowing marker handwriting, arrows and simple diagrams draw themselves in the space around them, in violet, mint and peach. The film only ever cuts between a wide board and a close-up of the same board.

## At a glance

| | |
|---|---|
| **Good for** | Teaching an idea: comparisons, processes, frameworks and "what is" videos. YouTube videos from 5 to 15 minutes. |
| **Not good for** | Product demos with app screens, fast promos and brand films. |
| **Best audience** | Technical and business viewers who want one idea explained clearly. |
| **Pros** | Keeps eyes on the screen, because something is always being drawn. Everything but the face is made with free tools. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar), and only simple drawings work. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/glow-marker
```

Then open and look at every image in `styles/glow-marker/examples/keyframes/` and pull a few frames from `styles/glow-marker/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/glow-marker/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, with what gets drawn beside each line, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice and the drawings timed to it (this style has no music and no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam. A black background is best, any room works |
| Handwriting, arrows, diagrams and glow | HTML canvas filmed in Chrome, starting from `kit/gm.js` | Required, free |
| Voice | The voice in the presenter footage. For an AI avatar with no voice, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, chest up, or an AI avatar) | A logo for the end card, up to three light brand colours for the ink |

**General vibe:** draw made-up examples. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

**How much face:** the presenter is on screen for the whole video, so when you ask how much of the video should show the face (stage 1), recommend all of it.

## Reference images

The folder holds our own example made in this style, for a made-up cafe planner called "Marrowby". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (27 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move | Start from this code. Change the drawings and words; keep the pen, the glow, the timing and the layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 27 seconds, so it is much faster than a real video.

Copy the look, not the content: use my drawings and my words, not our cafe, cupboard and lists.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9. For 9:16, put the presenter in the lower half and the ink above.
- **Stage.** True black, with no texture and no gradient.
- **Presenter.** In the middle, chest up, exactly as filmed: no colour change. Footage shot on black blends straight into the stage. Footage from a normal room sits in a rounded window that runs off the bottom edge.
- **Ink.** Every line is a pen stroke, about 5.5 px wide at 1080p (titles 7 px), round ends, with a tight glow and a wide soft one. Each ink is paler near the top of the frame and deeper lower down. Once drawn, it never moves.
- **Colours.** Stage black `#000000`: the whole background. Violet, top `#E08BFF`: first side of the story, near the top. Violet, low `#9C5EFF`: the same ink further down. Mint, top `#D6FFF6`: second side of the story, near the top. Mint, low `#7DEBE4`: the same ink further down. Peach, top `#FFD8BE`: arrows, underlines, ticks, small drawings. Peach, low `#F7A3A6`: the same ink further down. Indigo `#5B34DE`: long lines that cross the frame. End violet `#5B2BE0`: the flat end card.

### On-screen type (drawn as pen strokes)

- **Main title:** Shadows Into Light, about 110 px at 1080p. Violet, written live, one wavy underline.
- **Side headings:** Shadows Into Light, 75 to 100 px at 1080p. One ink per side, or peach if neutral.
- **List items:** Shadows Into Light, about 75 px at 1080p. Same ink as their heading.
- **Notes:** Shadows Into Light, about 65 px at 1080p. One or two short lines.
- **Words in a close-up:** Shadows Into Light, about 120 px at 1080p. Two or three words, beside the face.
- To use another thin handwriting font, turn it into strokes with `kit/trace_font.py`.

## Shot types

1. **Title board.** The presenter in the middle, a handwritten title above, a drawing on one side and a number on the other.
2. **Close-up.** The same board, bigger. The title runs off the top edge and new words are written beside the face.
3. **Loop.** Four words and four arrows make one circle right round the presenter.
4. **Long line.** A bracket gathers a list, then one line crosses the presenter to the result.
5. **Drawn cupboard.** A box with shelves fills with small doodles, and one gets crossed out.
6. **Two lists.** One ink per side: the old way on the left, the better way on the right.

## Motion and pacing

- **The title writes itself.** Pen: A small white point leads each stroke. About two letters a second in a real video; our short example is four times as fast. Order: Letter by letter, left to right, each letter in the order a hand would draw it. Underline: One wavy stroke in the second ink, straight after the last letter. Small notes: Fade up whole in about half a second.
- **Hard cut to a close-up.** Cut: No zoom move: a straight cut to the same board, 1.5 to 2 times the size. Drawing: Stays exactly where it was, so the title runs off the top edge. Length: Hold a close-up for 5 to 17 s, then cut back to the wide board. Words: Write one more line beside the face after the cut.
- **A loop drawn round the presenter.** Word: Each word fades up whole. Arrow: Then an arrow is drawn to the next one, in 0.4 to 0.7 s. Head: The arrowhead is two short strokes, added last. In front: The lowest arrow passes in front of the presenter, never over the face.
- **One long line to the result.** List: Each number is written, then its word fades in. Bracket: Gathers the list in one stroke of about 0.4 s. Line: One dark wavy line crosses in front of the presenter in 1.3 to 1.5 s. Result: A small drawing appears as the line arrives.
- **A drawn box fills up.** Outline: The box is drawn as one stroke, then its shelves. Doodles: Fade up shelf by shelf, about 0.5 s apart. Change: Two quick strokes cross the fish out, in 0.35 s. Ink: Violet for the box, peach for what is inside, mint for the decision.
- **Two lists, two inks.** Heading: Written live, then underlined. Items: A small mark is drawn, then the word fades in, about 0.3 s apart in our short example. Sides: One ink per side, so nobody needs a label to tell them apart. Finish: A wavy stroke under the line that matters most.
- **Pacing:** a wide board stays up for 20 to 30 seconds and gains one item at a time. A close-up lasts 5 to 17 seconds and covers the part where nothing new is drawn. That is about one cut every 16 seconds. Each topic starts on a clean black stage.

## Sound

- **Voice:** leads everything, recorded close to the mic in a quiet room. Draw each thing as its name is said.
- **Music and sound effects:** none. If I ask for music, keep it about 20 dB under the voice.
- **Mix:** about -15 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what is drawn (one to three words, or one simple drawing). Mark where each topic starts a clean board, and where the film cuts to a close-up. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Boards.** Give every topic one of the six shot types and choose which ink each side of the story gets.
3. **Cost check.** The ink spends no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per board, made with the kit, with a frame of the presenter in place.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Draw.** Build each board from the closest page in `kit/`. Start each word or drawing when the voice names it.
8. **Render** each page with `cap.py`, then join them with hard cuts and add the voice.
9. **Check** a frame every half second: no ink over the face, no words touching, nothing cut off by accident.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage true black, so the ink glows.
- Do put the presenter in the middle and use the space on both sides.
- Do draw lines and arrows live, and fade finished words up whole.
- Do give each side of the story its own ink, and join things with peach.
- Do add one item at a time, as the voice gets to it.
- Do cut to a close-up when you explain and nothing new is drawn.
- Don't put ink over the face. Crossing the chest or a shoulder is fine.
- Don't let the ink wobble or shake once it is drawn.
- Don't mix in typed fonts, cards or app screens on the same board.
- Don't use more than three inks on one board. The dark line counts as violet.
- Don't zoom slowly into the presenter. Cut instead.
- Don't copy the example's drawings, words or name. Copy the look.

## Style values

```yaml
style: Glow Marker
format: 16:9
stage: "#000000"        # true black, no texture
presenter: { middle of the frame, chest up, in a rounded window that runs off the bottom edge, footage as filmed }
ink:
  violet: { top: "#E08BFF", low: "#9C5EFF" }   # first side of the story
  mint: { top: "#D6FFF6", low: "#7DEBE4" }     # second side
  peach: { top: "#FFD8BE", low: "#F7A3A6" }    # arrows, underlines, ticks, doodles, neutral headings
  long-line: { top: "#8A55FF", low: "#4A2BD0" }
  width: 5.5px at 1080p, round ends (titles 7px)
  glow: { tight: 8px blur at 36%, wide: 24px blur at 25% }
type:
  font: Shadows Into Light   # free, Google Fonts, drawn as pen strokes
  title: 110px at 1080p
  item: 75px at 1080p
  close-up: 120px at 1080p
motion:
  write: { real video: about 2 letters a second, short promo: about 8 }
  word-in: { fade up whole, time: 0.45s }
  arrow: { drawn, time: 0.4-0.7s, head last }
  long-line: { drawn, time: 1.3-1.5s, passes in front of the presenter }
  settled ink: does not move
camera: { wide board, close-up at 1.5 to 2 times, hard cuts only }
pacing: { wide: 20-30s, close-up: 5-17s, cut every ~16s, clean stage per topic }
sound: { voice only, no music, no effects, about -15 LUFS }
end-card: { flat "#5B2BE0", white handwriting }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/glow-marker/) again and compare: every move in your video matches its clip there.
- The stage is true black, and the ink glows without looking blurry.
- No ink covers the face.
- Every drawing starts on the word it stands for, and stays still once drawn.
- Each side of the story keeps one ink from start to end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
