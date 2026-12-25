# Mustard Placard video style

A talking-head style with retro caption boxes. The presenter fills the screen most of the time. Flat placards in mustard, tomato, blue and white snap open beside them, each with a thick ink outline and a hard ink shadow. Stripes or a slanted cut lead to mustard chapter cards and white dotted boards, where the face moves into an outlined card.

## At a glance

| | |
|---|---|
| **Good for** | Advice, how-to and list videos with clear sections. YouTube videos from 5 to 20 minutes. |
| **Not good for** | Product demos with lots of screens, quiet luxury brands, emotional stories. |
| **Best audience** | People who came to learn something from a person they can see and trust. |
| **Pros** | Easy to follow and quick to make: a few box types cover the whole video. Free tools only, apart from the optional AI face. |
| **Cons** | Needs a speaker on camera. The loud colours do not suit every brand. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/mustard-placard
```

Then open and look at every image in `styles/mustard-placard/reference/` and pull a few frames from `styles/mustard-placard/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/mustard-placard/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note which placard, card or board is on screen, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Placards, badges, wipes and lists | **JavaScript canvas**, filmed frame by frame in Chrome with Playwright, starting from `kit/moves/` | Required, free |
| Presenter | **HeyGen** (your digital twin or a stock presenter) | Your own webcam or camera footage. No face: use only the mustard cards and white boards |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Your own voice from the face footage |
| Font | Outfit. Included in `kit/moves/` | Already included |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The subject, and its three to six sections or tips | Presenter footage (1920x1080 or larger), a logo |
| Thought leadership | The idea in one sentence and the three to six points behind it | Presenter footage, a logo, one or two screenshots (1600 px wide or more) for short cutaways |

**General vibe (no product files):** both types work with placards, badges and plain icons only. Never show made-up results as if my product made them.

**Does not make:** promo, product demo, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up loyalty card called "Stampwick". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (27 s, 16:9, silent) | Watch it first, start to end. It squeezes every move together, so a real video is much slower |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six more moments, most caught halfway | The target for the opening slit, the stripes, the slanted cut, the letters, the badge and the stamps |
| `kit/` | The code for every scene | Start from this code. Change the words, icons and colours. Keep the outlines, shadows and timing |

Copy the look, not the content: use my subject and my words, not our coffee shop story.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, keep the face on top and put notes and lists in the lower half.
- **Colours.** Mustard `#F8B71C`, tomato `#F0604A`, blue `#2379C4`, ink `#17181C`, white. All flat. If I have brand colours, use those for mustard, tomato and blue, and keep the ink dark.
- **Placard.** A square-cornered box with a 7 px ink outline and a solid ink shadow 12 px down and right. Bold capitals, centred, one to four words. Always straight.
- **Note.** A white box for longer lines: normal case, bold, left aligned, up to three lines. A round badge sits on one corner and a small tag can sit on top.
- **Badge.** A circle 130 to 175 px wide with the same outline, holding one icon or one number.
- **Chapter card.** Mustard with a fine square grid. A small numbered tag, a big white title placard, two lines of text, and one striped shape in a corner.
- **Board.** Near white `#FDFDFC` with small grey dots. A header placard, a list with small outlined arrows, and the presenter in an outlined card with a patch of dark dots behind one corner.
- **Presenter.** Use the footage exactly as filmed. Keep every box clear of the face.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

All Outfit. Sizes at 1080p.

- **Title box:** Outfit Bold, capitals, about 87 px. Ink on white.
- **Header box:** Outfit Bold, capitals, 59 to 69 px. White on tomato, ink on mustard.
- **Small box or tag:** Outfit Bold, capitals, 38 to 53 px. White on tomato or blue.
- **Note text:** Outfit Bold, about 47 px. Ink on white, up to three short lines.
- **Sentence:** Outfit Bold, 53 to 57 px. Ink, one coloured word at most.
- **Small note:** Outfit Medium, 33 to 39 px. Ink.

## Motion and pacing

Things arrive fast, then sit completely still. On each box, the shadow lands last.

- **A note snaps open.** A thin line opens into a white box in about 0.3 s. Text rises in line by line, about 0.13 s apart. A round badge draws itself clockwise in about 0.6 s. The hard shadow grows out last, over about 0.5 s.
- **Stripes wipe to a chapter card.** Black, blue and tomato bands cross the frame in about 0.85 s. The tag opens first, the title box about 0.2 s later. A striped shape slides up into the corner and stops. The sentence swings in letter by letter, about 60 letters a second.
- **A slanted cut to the board.** A diagonal black edge crosses the frame in about 0.75 s. The same shot carries on inside an outlined card. A small arrow pops, then its line fades in over about 0.45 s. A tomato box closes the list on the corner of the card.
- **Boxes climb like stairs.** Each box starts as a block of plain colour for about 0.1 s. The outline and the word appear at once, then the shadow. A token hops up one step for each visit. A few short lines burst out on the last step.
- **Two bars and a verdict.** The first bar grows as its price counts up, in about 0.9 s. The second bar is one sixth as long, true to the numbers. A dashed line measures the space between them. A round badge draws in with the answer.
- **A panel pushes the face aside.** The panel slides in from the side in about 0.8 s and the face moves over. A mustard box opens across the edge, half on the face side. Cups stamp in about 0.2 s apart, each shrinking onto its circle. The last stamp is mustard, with a star.
- **Pacing.** In a real video, about 60% full-frame presenter, 32% white boards, and the rest mustard cards and short cutaways. A chapter card stays 4 to 6 seconds. Time each placard to the word on it.

## Sound

- **Voice:** leads. One clear, close take for the whole script.
- **Music:** optional, very quiet, under the opening only. This folder ships no music, and our example is silent. Ask me for a track, or find a public-domain (CC0) one and show me the source.
- **Sound effects:** none. The boxes already land on the spoken word.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Split the subject into numbered sections. Write the title of each chapter card and the spoken script. Beside each line, note which placard, note or board is up and which word it lands on. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Colours.** Pick what tomato and blue stand for (for example the costly way and the better way) and keep it for the whole video.
3. **Cost check.** The drawing costs nothing. If I want an AI face or voice, tell me the HeyGen and ElevenLabs cost first.
4. **Sheet.** Film one frame per scene with `kit/moves/cap.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice and face.** Make or take in the voice, get the word timings, then make the face footage from the same audio, so the lips match.
6. **Build** the scenes from the pages in `kit/moves/`. Each scene is one function of time. Move the start times to the word timings.
7. **Film** each scene with `cap.py`.
8. **Join and mix** with `kit/assemble.py` as the starting point. It makes a silent film; add the voice and music with ffmpeg.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do open each box on the word it shows, not before.
- Do give every box the same outline and the same shadow, down and to the right.
- Do let the shadow land last. It makes the box feel solid.
- Do keep boxes low or to the side, clear of the face.
- Do start each section with a mustard card and a number.
- Do hold everything perfectly still once it has landed.
- Don't tilt, wobble or bounce the boxes after they land.
- Don't use soft shadows, gradients or rounded boxes.
- Don't put more than three boxes over the presenter at once.
- Don't write a whole sentence in capitals. Placards hold one to four words. Longer lines go in a white note.
- Don't leave a board up without adding to it. Bring in a new line as you say it.
- Don't copy the example's words, name or coffee shop story. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Mustard Placard
format: 16:9   # all sizes below are at 1920x1080
colours: { mustard: "#F8B71C", tomato: "#F0604A", blue: "#2379C4", ink: "#17181C", white: "#FFFFFF", board: "#FDFDFC" }
box:
  outline: 7px ink
  shadow: 12px down and right, solid ink, no blur
  corners: square
  text: capitals, bold, centred, one to four words
note: { white box, normal case, bold, left aligned, up to three lines, ~47px, badge on one corner }
badge: { circle 130-175px wide, 7px outline, one simple icon or number }
presenter: { full frame most of the time; on boards in an outlined card 660x620, or a 348px square; footage as filmed }
grounds:
  chapter: mustard with a fine square grid, one striped shape in a corner
  board: near white with small grey dots, a patch of dark dots behind one corner of the face card
type:
  font: Outfit   # free, Google Fonts
  title-box: { weight: 700, size: ~87px }
  header-box: { weight: 700, size: ~64px }
  sentence: { weight: 700, size: ~55px }
  small: { weight: 500, size: ~39px }
motion:
  box-open: { from: thin slit, time: 0.27s, small overshoot }
  box-flash: { plain colour for 0.12s, then outline and word }   # for boxes over the presenter
  shadow: { starts 0.25s after the box, grows for 0.55s }
  badge: { drawn clockwise from the top, 0.55s }
  letters: { 0.016-0.02s apart, each 0.3s, grow and swing up into the line }
  list-line: { arrow pops 0.3s, text fades 0.45s }
  slanted-cut: { 45 degrees, ink edge 9px, 0.75s }
  stripe-wipe: { ink, blue, tomato bands, 0.85s }
  side-panel: 0.8s
  after landing: no movement
sound:
  voice: leads
  music: very quiet, opening only (optional)
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/mustard-placard/) again and compare: every move in your video matches its clip there.
- Every placard opens on the word it shows.
- Every box has the same outline and the same shadow, down and to the right.
- No box covers the face, and the lips match the voice.
- Text and boxes stay perfectly still once they land.
- Bars and numbers are drawn to scale.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every claim about my product came from me.
- The final file plays from start to end with sound.
