# Pastel Domino video style

A friendly teaching style led by a presenter. Each step of the advice is a chunky pastel domino with a letter on it. The page is warm off-white with one big soft wave, and the presenter shrinks to a small card while rows, notes and bars build beside them.

## At a glance

| | |
|---|---|
| **Good for** | Advice in three to five steps: frameworks, habits, how-to guides and research made simple. YouTube videos from 5 to 15 minutes. |
| **Not good for** | Launch films, product demos with many app screens, very serious topics. |
| **Best audience** | Busy people who want clear, friendly advice they can use today, on YouTube. |
| **Pros** | Easy to remember: every step has its own domino, letter and colour. Free tools only, apart from the optional AI face and voice. |
| **Cons** | Needs a face for most of the video, and a topic that breaks into a few short steps. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pastel-domino
```

Then open and look at every image in `styles/pastel-domino/reference/` and pull a few frames from `styles/pastel-domino/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pastel-domino/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 30% recommended, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content, and beside each line note what the page shows, and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Dominoes | **three.js**, filmed frame by frame in Chrome with Playwright, starting from `kit/moves/domino.js` | Required, free. Included |
| Rows, notes, bars and cards | **HTML and CSS**, filmed the same way, starting from `kit/moves/` | Required, free |
| Presenter | **HeyGen** (your digital twin or a stock presenter) | Your own webcam or phone footage |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Your own voice from the face footage |
| Music | `sounds/music.ogg`, a calm public domain loop | Included |
| Fonts | Fraunces, Instrument Sans, Caveat. Included in `kit/moves/` | Included |
| Assembly | Python and ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, and the three to five steps it is made of | Presenter footage (1920x1080 or larger), real numbers with their sources, a logo |

**General vibe (no product files):** an explainer can use dominoes, rows, notes and bars only. Never show made-up results as if my product made them.

**Does not make:** promo, product demo, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up planner called "Hushby" that keeps meetings short. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (29 s, 16:9, quiet music, no voice) | Watch it first, start to end. It squeezes every move together, so a real video is much slower |
| `examples/keyframes/` | Seven frames from it, one per shot type plus the end card | Check every frame you make against them |
| `reference/frames/` | Six more moments, caught halfway | The target for the rising dominoes, the flip, the page push, the strike, the highlighter and the landing card |
| `kit/` | The code for every scene | Start from this code. Change the words, colours and layouts. Keep the type and the timing |

Copy the look, not the content: use my subject, my steps and my words, not our meeting story.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the face card above the page and stack the dominoes two by two.
- **Page.** Warm off-white `#F8F6F4` with one big soft wave in `#EBE4E1`. Mirror the wave when the face card is on the right.
- **Dominoes.** Real 3D blocks, 1 wide to 1.76 tall, soft corners, a letter above a white line and dots below. The number of dots is the step number.
- **Step colours.** Green `#7FC592`, orange `#FF9B6B`, blue `#6CC4EE`, purple `#B39DEF`, pink `#F7A9C0` for a fifth. A step keeps its colour for the whole video. If I have brand colours, use soft versions of them here.
- **Other colours.** Yellow `#FCE08C` only highlights. Red `#EE4B35` only crosses out. Key words in titles are `#E9642C`.
- **Presenter, full screen.** Use the footage exactly as filmed. Dominoes stand at both sides, one line on an off-white card sits low over the chest. Never cover the face.
- **Presenter, small card.** 405 by 570 px at 1080p, corners 33 px, a thin `#C9C2F2` edge, at the left or the right.
- **Rows.** Pale green `#E3EFE1` and pale blue `#E0F3FB`, corners 24 px, a small pill, a title and one icon.
- **Bars.** The weak option is grey dots, the better one is solid orange.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

Sizes at 1080p.

- **Titles, rows and domino letters:** Fraunces Bold with its Soft setting at 100, 46 to 55 px (letters about half the domino's width).
- **Big numbers:** Fraunces Bold, about 69 px.
- **Labels and notes:** Instrument Sans, 30 to 41 px.
- **Sticky notes:** Caveat SemiBold, 54 to 66 px.

## Motion and pacing

Words and rows fade up a few pixels. Only the dominoes and the framed cards make big moves. Hard cuts between scenes.

- **Dominoes rise beside the presenter.** They float up from below in about 0.75 s each, 0.15 to 0.2 s apart, and settle softly. They start with dots on both halves, then turn half a turn to show their letters (our own twist).
- **The next domino steps forward.** The page pushes up over the presenter in 0.6 s. The current domino grows by half in 0.5 s, its dots shrink away and its words come in. Finished dominoes keep their words and lean a little (our own twist).
- **A vague row gets rewritten.** Rows fade up 0.2 s apart. A red line crosses the old words in 0.3 s. The old words fade and the new ones come in one by one. White tags with green ticks say why it is better.
- **Dotted bar, solid bar.** The weak bar grows first, the better one on the word that names it. Both numbers count up in 0.6 s. A green tag names the gap.
- **A highlighter runs along the note.** The note fades in line by line. Yellow runs along the key lines at reading speed. A handwritten sticky note lands on the corner.
- **A recap that piles up.** Framed cards slide up from below in 0.55 s and land about a degree crooked. A pill on each card names its step, in that step's colour.
- **Words.** Each one takes 0.22 s, 0.11 s apart at the fastest. In a real video, land each on the word you say.
- **Pacing.** Swap between full screen and the small card about every 11 seconds. The dominoes come back for about 3 seconds at each new step. About 31% full-screen face, 52% small card with graphics, 10% dominoes alone.

## Sound

- **Voice:** leads all the way through. Warm and relaxed.
- **Music:** `sounds/music.ogg`, about 20 dB under the voice. A little louder in the first 25 seconds. Stop it for the part that matters most.
- **Sound effects:** none.
- **Mix:** about -14 to -16 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write one title, the three to five steps, and the spoken script. Give each step a letter (or a number), a colour and two or three words. The letters may spell a word, but never bend the advice to make them fit. Beside each line, note the scene and which word lands on which spoken word. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Cost check.** The graphics cost nothing. If I want an AI face or voice, tell me the HeyGen and ElevenLabs cost first.
3. **Sheet.** Film one frame per scene with `kit/moves/cap.py`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

4. **Voice and face.** Make or take in the voice, get the word timings, then make the face footage from the same audio, so the lips match.
5. **Build** the scenes from the pages in `kit/moves/`. Each scene is one function of time, `SCENE(t)`. Set the steps in `SET` in `domino.js`. Move the times at the top of each page to the word timings.
6. **Film** each scene with `cap.py`.
7. **Join and mix** with `kit/assemble.py` as the starting point. It joins the scenes with the music only; add the voice with ffmpeg.
8. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do turn your advice into three to five short steps, and give each one a domino, a letter and a colour.
- Do bring the dominoes back each time a new step starts.
- Do keep the presenter on screen in the small card while the graphics build.
- Do land each word or row when the voice says it.
- Do show the weak option in grey dots and the better one in solid orange.
- Do say where your numbers come from, in small type.
- Don't change a step's colour halfway through.
- Don't put cards over the presenter's face.
- Don't fill the page before the voice gets there.
- Don't bounce the rows and text. Only the dominoes and framed cards make big moves.
- Don't add clicks or whooshes to the moves.
- Don't copy the example's words, name or meeting story. Copy the look.

## Style values

```yaml
# Style values for Claude to follow. You don't need to edit these.
style: Pastel Domino
format: 16:9
stage: { bg: "#F8F6F4", wave: "#EBE4E1" }   # one big soft wave, mirrored when the face card is on the right
presenter:
  full: { as filmed, no grade }
  card: { size: 405x570 at 1080p, radius: 33px, edge: "#C9C2F2", side: left or right }
dominoes:
  colours: { green: "#7FC592", orange: "#FF9B6B", blue: "#6CC4EE", purple: "#B39DEF", pink: "#F7A9C0" }
  shape: { ratio: 1:1.76, depth: ~20% of width, corners: soft, letter above a white line, dots below }
  dots: step number (1 to 5)
colour: { ink: "#171513", highlight: "#FCE08C", strike: "#EE4B35", key-word: "#E9642C" }
rows: { green: "#E3EFE1", blue: "#E0F3FB" }
bars: { weak: grey dots on "#DDD5D0", strong: "#FF9B6B", gap-tag: "#CDEBD4" }
type:
  title: { font: Fraunces 700, SOFT: 100, size: 46-55px at 1080p }
  number: { font: Fraunces 700, size: 69px at 1080p, counts up in 0.6s }
  label: { font: Instrument Sans 500-600, size: 25-40px at 1080p }
  sticky: { font: Caveat 600, size: 54-66px at 1080p }
motion:
  words: { fade + rise 13px, time: 0.22s, gap: 0.11s }
  rows: { fade + rise, time: 0.4s, gap: 0.22s }
  domino-rise: { time: 0.75s, soft settle, gap: 0.17s }
  domino-turn: { half a turn, dots to letter, 0.5s, gap: 0.13s }
  domino-grow: { scale: 1.5, time: 0.5s, dots to words }
  page-push: { up, 0.6s, ease in-out }
  strike: 0.28s
  highlight: { linear, reading speed }
  recap-card: { up from below, 0.55s, lands 0.5-1.3deg crooked }
  cuts: hard
pacing: { swap full screen and card: ~11s, dominoes: ~3s per step }
sound:
  voice: leads
  music: { soft, ~20 dB under the voice, stops for the key part }
  sfx: none
  master: { loudness: -16 to -14 LUFS for YouTube, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/pastel-domino/) again and compare: every move in your video matches its clip there.
- Every word, row and number appears on the word that names it.
- Each step keeps its colour, letter and dots from start to end, and every step is named at least once.
- No domino or card covers the face, and the lips match the voice.
- Words stay still once they have landed.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every number has a real source.
- The final file plays from start to end with sound.
