# Lamplight video style

A software tutorial style. A presenter in a dim room opens each step to camera, then the film moves into a bright, airy app where the work happens. The app is almost white, with a soft blue glow pooled behind the box you type in. The cursor leads the eye, the camera leans in a little on what it clicks, finished files float in as windows with a big soft shadow, and a sweep of slanted blue and lilac bands brings the presenter back.

## At a glance

| | |
|---|---|
| **Good for** | Software tutorials and product walk-throughs: how to use an AI tool, set up a feature, or finish a job in an app. 5 to 15 minute YouTube videos. |
| **Not good for** | Short hype promos and dark, moody brands. |
| **Best audience** | People learning a tool on YouTube, a help centre or a course page. |
| **Pros** | Clear and easy to follow. The screens stay bright and sharp, the cursor leads the eye, and the presenter only needs to open each step. |
| **Cons** | Long screen stretches need a good voice-over to hold attention. A face needs your own footage or an AI avatar tool. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lamplight
```

Then open and look at every image in `styles/lamplight/reference/` and pull a few frames from `styles/lamplight/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lamplight/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). This style has a presenter, so ask how much of the video should show the face (about 10%, about 15% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost, and whether I will film myself instead. It is screen heavy, so tell me it performs best with my own screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Presenter on camera | **Your own talking-head recording** (best), or **HeyGen** (your digital twin or a stock presenter) | Optional. With no face, the screens carry the video |
| App screens, windows, cursor, push-ins, wipe | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/`. Or my real screen recordings | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings. Or the presenter's own voice | Record the script yourself, or any text-to-speech you have. Claude gets word timings with Whisper |
| Music and effects | Public-domain (CC0) calm music and soft swishes | Free |
| Assembly | ffmpeg, Python, the Figtree font (in `kit/fonts/`) | Free |

No image or video model is needed: the screens are drawn in code. Only Claude and the free tools are required. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** product demo, explainer (tutorial), promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Product demo | The steps to show, and screen recordings or screenshots of each step (1920x1080 or larger) | A talking-head clip of the presenter, a logo, brand colours |
| Explainer (tutorial) | None in the general vibe: Claude draws a clean made-up app for the steps | Screen recordings of the real tool, a talking-head clip |
| Promo | Product name, three or four features, 2 or 3 screenshots (1600 px wide or more) | A logo, a talking-head clip |

**General vibe (no screenshots):** a tutorial can use simple made-up screens drawn in code, like our example. Never show made-up figures as if they were real ones about my product.

**Presenter:** the presenter opens each part on camera and is on screen about 15% of the time. Use my own footage exactly as filmed, or a HeyGen clip; never draw or generate a new face. No colour grade or filter on the footage. Keep the product name and every card clear of the face.

**Does not make:** thought leadership with no screens, testimonials, social shorts under about 30 seconds. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up admin helper called "Penrow" and a made-up tea company. The presenter is a HeyGen digital twin clip. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (20 s, 16:9, silent on purpose) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the name popping in, the prompt typing, a switch flipping, a window swinging in, a note rising, the striped wipe |
| `kit/` | The code for all seven moves | Start from this code. Change the words, app and screens; keep the light, timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my product, not our tea shop and app.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, put the presenter in the top half and the screen below, and crop app screens to one column. Sizes below are for 1920x1080; scale them to the short side.
- **Two worlds that never mix.** The presenter in a dim room lit by one or two practical lights (a warm lamp, or coloured light), shallow focus. The app: canvas `#FAFBFC`, top bar white with a thin line `#EEF0F4`, borders `#E6E8EE`, text `#1F2430`, muted labels `#6B7280`.
- **The glow.** A soft ellipse of blue `#5A91FF` fading to lilac `#B9A6FF` sits behind the box you type in. It is the only colour on the app's canvas.
- **Accent.** Action blue `#3B6FF5` only: the send button, switches that are on, a highlighted row or sentence. Swap it for my brand colour if I said yes to my site's brand.
- **Windows.** Finished files (a sheet, a doc) arrive as white windows with a light grey title bar, radius about 21 px, and a big soft shadow (about 60 px blur, 40% black) over the slightly blurred app.
- **Product name on the presenter.** The mark and a very large name lower left, over the shoulder, never over the face.
- **Wipe.** Six slanted bands in light and dark blues and lilac, soft-edged and blurred, sweeping across.
- **Words are drawn in code.** Every word on screen is set in HTML.

### On-screen type (set in code)

- **Font:** Figtree (free, Google Fonts; included in `kit/fonts/`).
- **Name on the presenter:** SemiBold, about 145 px, white.
- **Greeting over the prompt box:** Medium, about 50 px, ink, centred.
- **Prompt and answer text:** Regular, 24 to 26 px. Answer headings SemiBold, about 32 px.
- **Labels, chips, hints:** Medium, 20 to 22 px, muted grey.

## Motion and pacing

- **Screens are calm.** The screen holds; the cursor and small camera moves do the work. Settled text never shakes or drifts.
- **Name pop:** the mark spins and pops in with a small overshoot in about 0.35 s; the name slides out from behind it. Hold it for 4 to 6 s.
- **Typing:** about 40 letters a second, with a blinking caret. The send button turns blue when the text is in, dips when clicked, and the box lifts by a few pixels while a working line with a spinner appears.
- **Push-in:** 7% to 14% over a whole shot, ease in and out, toward what the cursor is about to click.
- **Cursor:** glides with ease in and out, dips to 82% size on a click.
- **Switches:** the knob slides in about 0.2 s, the track turns blue, a blue ring fades out round it.
- **Window in:** swings in on a 3D hinge from a steep angle and lands in about 0.3 s, with a small overshoot settled by 0.5 s. The app behind blurs about 3 px and fades a little.
- **Note rises:** a document rises into the right half in about 0.5 s while the answer slides left; a sentence then fills with a blue highlight, left to right, in 0.4 s.
- **Striped wipe:** six bands, about 0.035 s apart, sweep across in about 0.5 s; the presenter shows in their wake.
- **Between scenes:** hard cuts. One burst of quarter-second cuts in the opening is fine.
- **Pacing:** the presenter for 2 to 16 s to open each part, then the screen for 30 to 100 s while the work happens. The presenter is on screen about 15% of the video.

## Sound

The voice carries it from start to end, over the presenter and the screens alike. Our example is silent on purpose, to show the picture only.

- **Voice:** the presenter's own voice, or one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as friendly and clear, at about 150 words a minute.
- **Music:** a quiet, warm bed at about 70 beats a minute, no vocals, about 20 dB under the voice the whole way.
- **Sound effects:** rare. A soft swish when a window comes in, a whoosh on the striped wipe and on a burst of fast cuts. No clicks on every cursor move.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a presenter opener with the product name (one or two lines), then each step as "presenter sets it up, screen shows it", a finished file or two coming in as windows, the striped wipe back to the presenter, and a short close. Mark which lines are on camera. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: presenter or screen; the move from `kit/`; the words; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** My own footage is free; with HeyGen, give the credit cost for the face share I chose. A voice adds one ElevenLabs take. Tell me the total.
4. **Sheet.** Change the words in the move pages and render one frame per shot (`python3 cap.py <move> <seconds> check <frame>`), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Presenter.** Extract the talking-head clip to 30 fps JPEG frames in `kit/face/<scene>/0001.jpg` and on (see `kit/README.md`). Use it exactly as filmed.
6. **Moves.** Adapt the pages in `kit/`: `title`, `prompt`, `connect`, `swing`, `split`, `wipe`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Redraw my screens as clean HTML, or put my screen recordings in place of the app. Look at a few frames of each before rendering all of it.
7. **Voice,** in one take with word timings. Fit each move's holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`), then lay the voice, music and the few effects on top with ffmpeg.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do open each step on camera, then move to the screen for the real work.
- Do keep the app bright and clean, with one blue accent.
- Do put a soft glow behind the box people type in.
- Do let the cursor lead the eye, with small push-ins on what it clicks.
- Do bring finished files in as floating windows with a big soft shadow.
- Do use one bold wipe to get back to the presenter.
- Don't darken or tint the app. The bright white is the point.
- Don't put a filter or grade on the presenter's footage.
- Don't add effects on every click. The voice carries it.
- Don't put the product name or a card over the presenter's face.
- Don't copy the example's tea shop, app, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lamplight/) again and compare: every move in your video matches its clip there.
- The app is near white, the glow sits behind the prompt box, and blue is the only accent.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- The presenter's footage is untouched and nothing covers the face.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
