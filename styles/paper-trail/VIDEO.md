# Paper Trail video style

A curious explainer that works like a detective story. The presenter's face sits in a big circle over close-up old newspapers, labels and archive screens. A dark plastic highlighter and a magnifier move over the page, and yellow marks the proof. When the story needs a guess or a joke it goes to a lined notebook with pencil doodles, or to a tall slice of the presenter beside a doodle that answers back. A case folder opens and closes each chapter.

## At a glance

| | |
|---|---|
| **Good for** | Questions with a surprising answer: why something looks the way it does, where an idea came from, what the numbers say. YouTube videos from 8 to 30 minutes. |
| **Not good for** | Quick promos, software walk-throughs, or topics with no sources to show. |
| **Best audience** | Curious viewers who like a story with proof. |
| **Pros** | Every claim is shown on a page, so viewers trust it. The hunt for the answer keeps them watching. |
| **Cons** | Needs good research, sources you have the right to show, and a speaker on camera (your own footage or an AI avatar). |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/paper-trail
```

Then open and look at every image in `styles/paper-trail/reference/` and pull a few frames from `styles/paper-trail/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/paper-trail/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write which paper, object or notebook page is on screen and which words get marked. List the source of every paper. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the marks timed to it, and a few quiet, real prop sounds only if I want them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam |
| Papers, pencil lines and camera | HTML canvas filmed in Chrome, starting from `kit/pt.js` | Required, free |
| Highlighter, magnifier, pencils and objects | **Blender**. The highlighter, magnifier and pencils are already in `kit/art/` | Required for new objects, free |
| Real papers and photos | Your own documents, or public-domain archives such as the Library of Congress | Make them in `kit/tex/`, and say they are made up |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts in `kit/fonts/` | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The question, the answer, three or more sources that prove it (scans, charts, labels, web pages; 2000 px wide or larger), and presenter footage (1920x1080 or larger, or an AI avatar) | A brand colour for the highlighter and magnifier, a logo |

**General vibe:** if I have no sources, use made-up papers and say on screen or in the description that they are made up. Never show a made-up paper as a real one.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 65%: 50% in the circle and 15% full frame, not 20%. If an AI presenter for that long costs too much, keep the face in the circle for the main proofs only, and say what the video loses.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, a made-up mystery about a town called "Harrowmere". The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (30 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for every move, the tools and the paper textures | Start from this code. Change the papers and words; keep the camera, the timing and the marks |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 30 seconds, so it is busier than a real video.

Copy the look, not the content: use my story and my sources, not our town, paint tin and red doors.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 30 frames a second. For 9:16, put the face circle at the top and the paper below it.
- **Pages.** Filmed close, tilted 3 to 8 degrees, with soft edges and light that falls off to one side. The paper has fibre, folds and uneven ink.
- **Presenter.** Full frame for a few seconds at a time, then in a circle about 41% of the frame height, in the same top corner every time. Beside the notebook, a full-height slice about 29% of the width.
- **Footage.** Exactly as filmed: no colour change, no dark corners.
- **Tools.** One dark colour for the highlighter and magnifier (use my brand colour), soft shadow, always in from the lower right.
- **Colours.** Newsprint `#CDCBC1`: old newspaper pages. Notebook `#D6D4CC`: the lined page for doodles. Ink `#2C2B29`: printed words and photos. Highlighter `#FFE726`: only on the proof. Bottle green `#1F4A40`: highlighter and magnifier. Pencil red `#BA201E`: crosses, rings and the punch line. Bubble teal `#12827C`: speech bubble words. Folder `#D8BC87`: the chapter card. Line blue `#7096B0`: notebook lines. Archive slate `#22313A`: top bar of the archive screen.

### On-screen type (set in code)

- **Newspaper headline:** Tinos Bold, about 165 px. Near black on newsprint, the page tilted.
- **Older headline, shop name:** Old Standard Bold, 165 to 190 px. For a second paper or a label, so sources look different.
- **Newspaper text:** Tinos Regular, about 27 px. Real sentences, never filler text.
- **Ads, labels and stamps:** Libre Franklin ExtraBold, 60 to 100 px, stamps up to 150. Black on white, white on black, or stamp red.
- **Archive screen:** Inter, 24 to 34 px. The bar at the top of the viewer.
- **Typed notes:** Courier Prime Bold, about 65 px. Dark ink on pale paper.
- **Speech bubble:** Figtree ExtraBold, capitals, about 65 px. Teal, last line in red.
- **Pencil notes:** Drawn in code, 75 to 95 px tall. Thin grey capitals, a little uneven.

## Shot types

1. **Full-frame presenter.** You talk straight to camera, for a few seconds at a time.
2. **Old paper with a face.** A tilted close-up of a printed page, your face in a big circle in one corner.
3. **Object under a magnifier.** A real thing with small print on it, and a magnifier that glides over the words.
4. **Archive screen.** A newspaper viewer with yellow search hits, zoomed in on a chart.
5. **Notebook page.** Pencil doodles and a few words on lined paper, no face.
6. **Talking doodle.** A tall slice of the presenter beside a doodle with a speech bubble.

## Motion and pacing

- **A clipping gets marked.** Cut: A hard cut from the presenter to the page. Slide: The page slides into place with real motion blur, in 0.3 to 0.4 s. Mark: The highlighter runs over the key words in about 0.4 s. Circle: Your face stays in the corner, same size and same place every time.
- **A folder lands as a chapter card.** Slide: The folder shoots in from the side in about 0.3 s, blurred along its path. Stamp: It stops, and a rubber stamp hits the corner. Jump: A jump cut to a closer shot, with the title already half written. Finish: One yellow swipe over the title.
- **Suspects in the notebook.** Draw: A doodle and its label are drawn line by line, with the pencil on the tip. Cross: Red pencil crosses out a wrong answer in about 0.25 s. Ring: A loose red ring goes round the one that is left, about 0.5 s. No face: The page has the screen to itself.
- **A magnifier finds the small print.** Glide: The magnifier moves over the label and stops on the clue. Cut: A hard cut to a close-up of the same label. Wait: The highlighter arrives and waits a beat, about 0.1 to 0.3 s. Swipe: It marks the words in about 0.3 s and stays there.
- **From the archive page to the chart.** Page: The page slides slowly, with search hits in yellow. Zoom: A snap zoom to the chart in about 0.4 s. Trace: The highlighter follows the line, slow at first and fast on the climb, about 0.9 s. Hold: It rests at the end while you explain.
- **A doodle answers back.** Split: You in a tall slice on one side, the notebook on the other. Lines: The words fade in line by line, about 0.3 s in all. Swap: The next line replaces the first, with no other change. Punch line: The last words are red.
- **Drift:** pages move 1 to 2% a second while held, never enough to shake the words.
- **Cuts:** a cut about every 2.5 seconds. Many stay on the same page or object, just closer.

## Sound

- **Voice:** leads everything. Start each mark on the word it proves.
- **Music (optional):** short pieces between chapters, not under the whole video.
- **Sound effects (optional):** real paper, pencil and marker sounds, quieter than the voice. Skip them if they distract.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Sources.** Find the papers first. Each one must move the story to the next clue. Note where each came from and whether I may show it.
2. **Script.** Two columns: what the presenter says, and what is on screen (which paper, which words are marked). Open with the odd fact, end each clue with the next question, and give the answer on a marked page. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

3. **Shots.** Give every part one of the six shot types.
4. **Cost check.** The papers and tools spend no credits. Tell me the cost of the avatar and voice, if I use them.
5. **Stills.** One finished still per shot, made with the kit, with a frame of the presenter in place.
6. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
8. **Papers.** Put my scans in `kit/art/`, or set new pages in `kit/tex/` and age them with `age.py`.
9. **Moves.** Build each shot from the closest page in `kit/`. Start each mark on the word it proves.
10. **Render** each page with `cap.py`, then join them with ffmpeg and add the voice.
11. **Check** a frame every half second: nothing over the face, no clipped words, no shaking print.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do start from real sources: old papers, labels, reports, photos.
- Do highlight only the words that prove your point.
- Do keep your face in the same corner, at the same size.
- Do tilt the pages a few degrees and let the edges go soft, as if filmed on a desk.
- Do go to the notebook when the story needs a guess, a list or a joke.
- Do end each clue with the question that leads to the next one.
- Don't fake a source. If a paper is made up, say so.
- Don't use yellow for decoration.
- Don't fill the screen with captions. The papers are the text.
- Don't let printed words shake or drift while people read them.
- Don't show a page for long without marking something on it.
- Don't copy the example's story, papers or words. Copy the look.

## Style values

```yaml
style: Paper Trail
format: 16:9
presenter:
  full frame: a few seconds at a time, slow push-in
  circle: { diameter: 41% of the height, one top corner, same place every time, footage as filmed }
  slice: { width: 29% of the frame, full height, beside the notebook }
paper: { newsprint: "#CDCBC1", notebook: "#D6D4CC", lines: "#7096B0", folder: "#D8BC87", ink: "#2C2B29" }
mark: { highlighter: "#FFE726" multiply 80%, paper under it a little lighter, pencil-red: "#BA201E", pencil: "#2E2E34" }
tools: { colour: "#1F4A40", highlighter + magnifier + pencils, soft shadow, enter from the lower right }
bubble: { words: "#12827C", punch-line: "#BA201E" }
camera: { page tilt: 3-8deg, drift: 1-2% a second, edges soft, light falls off to one side }
type:   # all free, Google Fonts
  newspaper: Tinos, or Old Standard for a second paper
  ads-labels-stamps: Libre Franklin 800
  archive-screen: Inter
  typed: Courier Prime 700
  bubble: Figtree 800, capitals
  pencil: single-line capitals drawn in code
motion:
  page-slide: { time: 0.3-0.4s, fast then slow, real motion blur }
  folder-land: { time: 0.3s, from one side, stamp, hold 0.5s, jump cut closer }
  swipe: { time: 0.3-0.4s, waits 0.1-0.3s before it starts }
  trace-a-line: { time: 0.9s }
  snap-zoom: { time: 0.4s, motion blur }
  cross-out: { time: 0.25s }
  bubble-lines: { line by line, 0.3s in all }
  scene-change: hard cut, or a blurred page slide
pacing: { cut: ~2.5s, face in circle: ~50% }
sound:
  voice: leads
  music: none all the time; short pieces between chapters
  sfx: real paper, pencil and marker sounds, quiet
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/paper-trail/) again and compare: every move in your video matches its clip there.
- No tool, paper or doodle covers the face.
- Every yellow mark sits on words that prove the point being spoken.
- Printed words stay steady enough to read.
- Every source is real and allowed, or clearly made up.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure came from me or a named source.
- The final file plays from start to end with sound.
