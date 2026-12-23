# Blue Memo video style

A talking-head teaching style. The speaker talks to camera at a mic, and every few seconds the video hard-cuts to something that shows the point: a clean white slide, a bold section card with a big blue number, a white card of bullets beside the speaker, a note with yellow highlights, or a dark app screen in a cobalt frame with the speaker small in a corner. Red marker strokes and boxes point at the one thing that matters.

## At a glance

| | |
|---|---|
| **Good for** | How-to, playbook and software walkthrough videos on YouTube, 8 to 20 minutes, led by someone who teaches a method or a tool. |
| **Not good for** | Launch films, ads, and videos with no speaker on camera. |
| **Best audience** | People learning a skill or a tool: marketers, founders, operators. |
| **Pros** | Easy to follow and quick to make: white slides, one blue, a red marker and a yellow highlighter. Works with your own camera footage. |
| **Cons** | Needs a speaker on camera. Plain on purpose, so the talk has to carry the video. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/blue-memo
```

Then open and look at every image in `styles/blue-memo/reference/` and pull a few frames from `styles/blue-memo/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/blue-memo/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| The speaker on camera | **My own talking-head footage**, or **HeyGen** (my digital twin, avatar model v6) | Required: this is a speaker style. Any camera works; Synthesia also works for an avatar |
| Slides, cards, notes and app screens | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Voice | The speaker's own voice from the footage | If the speaker is a HeyGen avatar, HeyGen makes the voice with the clip |
| Music and effects (optional) | Any public-domain (CC0) quiet music bed and soft whooshes | Our example is silent. Skip them, or ask ElevenLabs for custom ones from the prompts under "Sound" |
| Assembly | ffmpeg, Python 3, the Inter font (in `kit/fonts/`) | Free |

No image or video model is needed: every slide and screen is drawn in code, and the speaker is real footage or an avatar clip. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), thought leadership, product demo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic and the points to teach, and the speaker: my own talking-head clip (1920x1080, the whole talk) or a HeyGen avatar | A logo, brand colour, 2 to 4 screenshots (1600 px wide or more) of a tool I show |
| Thought leadership | The talk itself (my footage or the script for an avatar) | A logo, real figures with their sources |
| Product demo | The talk, plus 3 to 6 screenshots or screen recordings of my product (1600 px wide or more) | A logo, brand colour |

**General vibe (no screenshots):** an explainer can show one simple made-up app screen. Never show made-up figures as if they were real ones about my product.

**Does not make:** promos, social ads or testimonials (no customer on camera). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up pitch inbox for booking podcast guests called "Tidemark". The speaker is a HeyGen avatar. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (30 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for a line rising, a bullet fading in, a highlight lighting up, the red box drawing, the pill sliding up and the bars rising |
| `kit/` | The code for every move | Start from this code. Change the words, notes and screens; keep the colours, timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my product, not our podcast pitches.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, put the speaker in the top half and the slide or card in the bottom half. Sizes below are for 1920x1080.
- **The speaker.** A plain talking-head shot at a mic in a dim room, centred, used exactly as filmed: no colour grade, no darkening, no vignette. The only tricks are jump cuts and a punch-in (about 1.15x) on the face.
- **White paper.** Slides sit on white `#FFFFFF` that fades to soft grey `#CDD0D6` at the edges.
- **The cobalt frame.** Speaker cards and app screens sit on a diagonal blue gradient: `#1038A8` > `#2160DC` > a pale streak `#B4D2FA` > `#1E58D6` > `#1038A8`.
- **Speaker card.** A white card (radius 14 px at 720p, soft shadow) on the frame, bullets on one side, the speaker in a rounded window with a dark rim on the other.
- **Title card.** Two heavy black lines on the paper, a huge section number in a blue gradient at the frame edge, and a slanted blue blade from one corner.
- **Notes.** A pale grey card `#F7F8FA` with a thin border, grey text with bold black lead-ins, and yellow `#F1F33C` highlights on the line that matters.
- **App screens.** A dark app `#111318` inset in the cobalt frame with a margin all round, the speaker small in a corner, a red `#E3141B` box drawn round one item, and a white chapter pill (big blue number + bold title).
- **Colour jobs.** Blue `#2F6FE4` marks one word or number per line. Red is only for marker strokes, ticks and callout boxes. Yellow is only for highlights. If I said yes to a site's brand, swap the blue for my brand colour and keep the red and yellow.
- **Words are drawn in code.** Every word on screen is set in HTML.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts; included in `kit/fonts/`).
- **Titles:** ExtraBold, about 120 px, black, two lines, letter spacing -0.015 em.
- **Section number:** ExtraBold, about 420 px, blue gradient.
- **Big numbers:** ExtraBold, about 250 px, black, count up.
- **Card bullets:** SemiBold, about 55 px, black with one blue phrase.
- **Card label:** SemiBold Italic, about 40 px, dark grey.
- **Notes:** Regular, about 33 px, grey, bold lead-ins.

## Motion and pacing

- **Cuts are hard.** No transitions between the speaker and the graphics.
- **Lines rise.** Each line comes up from about 60 px below with a short vertical smear in about 0.3 seconds, lines 0.2 seconds apart.
- **Bullets fade in** from a soft blur in about 0.5 seconds, each one landing with the voice (about 1 to 1.5 seconds apart).
- **Highlights fade in** over 0.7 to 1 second. They fade; they do not swipe.
- **Marker strokes** draw in 0.25 to 0.4 seconds, a little tapered and wobbly like a real marker.
- **Callout box:** a red box draws itself round one item in about 0.4 seconds.
- **Chapter pill:** slides up from the bottom edge in 0.4 to 0.5 seconds.
- **Numbers** count up in about 1.3 seconds, fast then slow; bars rise one by one, 0.16 seconds apart, with a small overshoot.
- **Holds:** slides and cards ease in very slowly (2 to 4% over the shot) so they never feel frozen. Settled text never shakes.
- **Pacing:** a cut about every 7 seconds. The speaker rarely holds the screen for more than 5 seconds early on; speaker cards can hold for 10 seconds while the bullets arrive; app walkthroughs run long with the speaker in the corner.

## Sound

The speaker's voice carries the whole video. Our example is silent, to show the picture only.

- **Voice:** the speaker's own voice from the footage, or the HeyGen avatar's voice.
- **Music (optional):** a quiet bed, about 64 beats a minute, no vocals, well under the voice (about 18 dB quieter).
- **Sound effects (optional):** few and soft. No dings.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | A cut to a slide or screen | "A short soft airy whoosh, no tone" |
  | Pop | A big word or number landing | "A soft muted pop, no tone" |

- **Mix:** -14 LUFS for YouTube, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the talk as short spoken paragraphs. Under each, name the graphic that cuts in: a slide, a title card for each new section, a speaker card with two or three bullets, a highlighted note, or an app screen. Open with a cold open (a claim struck out in red marker). Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: speaker or graphic; the move from `kit/`; the words; the length. Save it as `storyboard.md`.
3. **Cost check.** This style needs no credits beyond the speaker clip. If the speaker is a HeyGen avatar, give its cost.
4. **Sheet.** Change the words in the move pages and render one frame per shot (`python3 cap.py <move> <seconds> check <frame>`), with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Speaker frames.** Extract my clip at 30 fps into `kit/face/<name>/0001.jpg...` (`ffmpeg -i clip.mp4 -vf fps=30 -q:v 2 face/talk/%04d.jpg`). Use them as filmed.
6. **Moves.** Adapt the pages in `kit/`: `talk`, `strike`, `title`, `card`, `highlight`, `screen`, `stats`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Redraw my screenshots as clean HTML inside `screen.html` so text stays sharp. Look at a few frames of each before rendering all of it.
7. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`), with hard cuts, then lay the speaker's audio under the whole film.
8. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do cut away from the speaker every few seconds to show the point on screen.
- Do keep slides white with a soft grey edge, and put cards and screens on the cobalt frame.
- Do make one word or number per line blue.
- Do use red only for marker strokes, ticks and callout boxes, and yellow only for highlights.
- Do number each section with a big blue title card.
- Do keep the speaker in a corner during app walkthroughs.
- Don't add transitions. Hard cuts only.
- Don't add accent colours beyond the blue, red and yellow.
- Don't put long paragraphs on screen. Highlight the one line that matters.
- Don't grade or filter the speaker footage. Use it as filmed.
- Don't copy the example's podcast pitches, app, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/blue-memo/) again and compare: every move in your video matches its clip there.
- The speaker footage has no filter on it, and no card or word covers the face.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Blue marks one thing per line, red only marks, yellow only highlights.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
