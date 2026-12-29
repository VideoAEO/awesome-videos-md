# Newsprint Moon video style

A vertical short that answers one odd question with old newspapers. The speaker sits in a circle near the top, like a moon. Under it, newspaper print fills the screen, jumps closer three times, and the quoted words turn yellow. Old photos sit over a darkened copy of an advert. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 45 seconds to 3 minutes about how something began: a company, a product, or an old habit in your trade. |
| **Not good for** | App demos, breaking news and step-by-step lessons. |
| **Best audience** | Curious viewers on a phone who like a small mystery. |
| **Pros** | Real pages do the work, so it feels trustworthy, and most shots are quick to make. No image credits to buy. |
| **Cons** | You need old pages you are allowed to use, and a question they really answer. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/newsprint-moon
```

Then open and look at every image in `styles/newsprint-moon/examples/keyframes/` and pull a few frames from `styles/newsprint-moon/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/newsprint-moon/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write which page, photo or advert is on screen and which words turn yellow. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the pages, yellow marks and captions timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Pages, marks, captions and moves | HTML canvas filmed in Chrome, starting from `kit/nm.js` | Required, free |
| Old pages, photos and adverts | Scans you are allowed to use, with the paper and date | For a made-up test, `kit/page.py` sets the type and `kit/ink.py` makes it look printed |
| Pictures you have no photo of | **Blender** as a Python module (`kit/blender/`) | Leave that picture out |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Nunito Sans, Domine, Libre Franklin, League Gothic and Old Standard TT | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | One odd question, two to five old pages, photos or adverts that answer it (scans, 2000 px wide or more), and footage of a person talking (1920x1080 or larger, or an AI avatar) | A name for the show, extra photos of the same place or product |

**General vibe:** every page must be real and mine to use, with the paper and date said or shown. Never make up a newspaper page for a real story. If I only want to see the look, use an invented shop and paper, and say so in the description.

**How much face:** in the circle for about 85% of the video, and full frame for about 10%, at the start and near the end.

**Does not make:** product demo, promo, testimonial, wide long explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, about a made-up shop called Hobcroft Hardware. The shop, town, newspaper and people are invented. The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the pages, pictures, words and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story, pages and words, not Hobcroft Hardware, its drills or the show name Back Issues.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, move the circle to a top corner and show two columns of print.
- **Circle.** Centre 540, 430, radius 292 px. It does not move, grow or get a border. The head fills about two thirds of it.
- **Speaker.** Exactly as filmed, in the circle and full frame: no colour change, no dark corners.
- **Print.** Grey or white paper, soft uneven ink, small specks. It is black and white, always.
- **Behind a picture.** When a photo does not fill the frame, put a bigger copy of an advert from the same story behind it, under 80% black.
- **No objects.** No marker pen, no hands, no magnifier, no browser window. The yellow fills in by itself.

- **Newsprint** `#CBCBC9`: scanned pages.
- **Clean scan** `#F7F7F7`: A second, whiter paper.
- **Ink** `#141414`: print, and the thin line round a mark.
- **Marker yellow** `#F0E12E`: only the words being quoted. It darkens on grey paper.
- **Caption grey** `#48484B`: caption boxes, slightly see-through.
- **Caption white** `#FFFFFF`: words in the caption boxes.

### On-screen type (set in code)

- **Question:** Nunito Sans SemiBold, 86 px. Four short lines in one grey box. It stays put while the picture changes.
- **Caption:** Nunito Sans SemiBold, 52 px. One or two short lines in a grey box, always at the same height.
- **Newspaper headline:** Libre Franklin Black, About 150 px on screen. Three short lines, set tight.
- **Second headline:** League Gothic, About 165 px on screen. For a different paper or a later date.
- **Newspaper story:** Domine, About 50 px, up to 160 px close up. Full lines, straight on both edges, about 30 letters a line.
- **Title card:** Old Standard TT Bold, 262 px. The show's name between two sets of rules.

## Shot types

1. **The question.** The speaker fills the frame, with the question in a grey box below the chin.
2. **The old photo.** A picture across the full width, over a darkened copy of an advert from the same story.
3. **The headline.** One column of a page. The key words are marked in yellow.
4. **The giant print.** A few words fill the screen. Other lines run off both edges.
5. **The printed picture.** A newspaper photo made of dots, with its caption line marked.
6. **The night photo.** One dark, warm picture fills the frame when the answer arrives.

## Motion and pacing

Long still holds, then very fast blurred moves. Print is completely still while it is being read. Photos may grow by about 6% while they are on screen.

- **The question that stays.** Hold: The question sits over the speaker for 1.5 s. Swap: The picture behind it changes. The question does not move. Push: The photo starts slowly, then speeds off to the left over 1 s. Land: The next picture arrives at full speed and slows down over 1 s.
- **The face rises like a moon.** Page: A photo sits over a darkened copy of an advert. Rise: The circle comes up from the bottom in 0.9 s and slows into place. Stay: It keeps that spot from here on: 292 px radius, centred, 430 px from the top. Drift: The photo grows about 6% while it is on screen.
- **The page that runs past.** Run: The page flies past in 0.7 s, blurred like microfilm. Stop: It stops dead with the headline under the circle. Mark: A yellow block fills across the key words in 0.16 s, then gets a thin black outline. Then: The next words light up when they are said, about 1 s later.
- **Three jumps closer.** Jump: The print gets bigger in 0.2 s, with a quick blur. Mark: The quoted words turn yellow about 0.4 s after each jump. Bigger: Story text goes from about 50 px to 80, 105 and 160 px. Hold: Each size stays completely still for about 1.3 s, so it can be read.
- **Dots that become a picture.** Start: The screen is only big dots of ink. Pull back: The camera pulls out to about a twelfth of the size in 1.65 s. Reveal: The dots turn into a printed photo, with its headline just below the circle. Mark: One line under the photo turns yellow.
- **The lights come on.** Dusk: The shop is dark, and the camera slides slowly along the front. Inside: The windows flicker once and light up. Sign: One second later the lamps over the sign come on. Answer: The lights land with the answer to the question.
- **Pacing:** newspaper for about 40% of the video, photos and adverts for about 45%. One page can hold for 15 seconds as long as the captions and marks keep changing.

## Sound

- **Voice:** leads everything. Mark each word as it is said.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my pages first and find the one surprise. Open with the question, answer it with quotes from the pages, and close with the answer in one line. Then two columns: what the speaker says, and which page or picture is on screen. Every quote must match the page word for word. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The pages and moves spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real pages.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Pages.** Straighten each scan and turn it grey. Write down where each quoted word sits (x, y, width, height), as in `kit/tex/pos.js`.
8. **Build** each move from `kit/nm.js`, each mark and caption on its spoken words.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: the marked words sit clear of the circle and the caption, nothing covers the face, no print moves while it is read.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do use real pages and say which paper and date they come from.
- Do mark only the words you are quoting, as you say them.
- Do hold the print completely still while it is being read.
- Do keep the circle and the captions in the same place all the way through.
- Do put a darkened copy of an advert behind pictures that don't fill the frame.
- Do ask one question at the start and answer it before the end.
- Don't draw a marker pen or a hand. The yellow fills in by itself.
- Don't slide or shake the page while someone is reading it.
- Don't mark a whole paragraph.
- Don't use more than one bright colour on the page.
- Don't make up a newspaper in a real video. Our page is invented, and only shows the look.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words, pages or name. Copy the look.

## Style values

```yaml
style: Newsprint Moon
format: 9:16, 1080 x 1920, 25 fps
colour:
  paper: "#CBCBC9"          # grey scan, light blotches and specks
  clean-paper: "#F7F7F7"    # a second source
  ink: "#141414"            # edges soft and uneven, never sharp
  mark: "#F0E12E"           # multiply over the print
  mark-outline: "#141414"   # 3-5px
  caption-box: "rgba(72,72,75,.88)"
type:
  captions: Nunito Sans SemiBold      # all free, Google Fonts
  story: Domine
  headline: Libre Franklin Black
  second-headline: League Gothic
  title-card: Old Standard TT Bold
  question: 86px, 4 lines
  caption: 52px, 1-2 lines
layout:
  circle: { x: 540px, y: 430px, radius: 292px }
  marked-words: { y: about 930px, below the circle }
  caption: { y: 1432px, centred }
  question: { y: 1330px, centred }
  picture: { full width, y: 300-1540px, or the whole frame }
  behind-picture: { the advert, enlarged, 80% black over it }
moves:
  picture-push: { 1s speeding up, cut at top speed, 1s slowing down }
  circle-rise: 0.9s, once
  page-run: { 0.7s, blurred, dead stop }
  mark: { fills left to right 0.16s, outline when full }
  jump-closer: { 0.2s, blurred, print grows to x1.6, x2.2, x3.2 }
  dots-pull-back: { from x9.5 to x0.8, 1.65s }
  advert-slide: { up from below, 0.6s }
  lights: { one flicker, inside first, sign 1s later }
  captions: hard swap
speaker: { as filmed, circle or full frame, hard cuts }
pacing: { newspaper: about 40%, pictures: about 45%, speaker full frame: about 10%, longest hold: 15s }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/newsprint-moon/) again and compare: every move in your video matches its clip there.
- Every quote matches the page, and the paper and date are named.
- Only quoted words are yellow.
- The circle and the captions are in the same place from start to end.
- The question from the start is answered before the end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
