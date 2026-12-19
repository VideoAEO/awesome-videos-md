# Callout Walkthrough video style

A long, friendly software tutorial led by a presenter. The presenter talks to camera from a warm home office; the screen recording takes over for each step, and the edit always tells you where to look: everything but the target dims and softens, a yellow box traces round the thing being named, and a thin line runs to a white caption that types itself in. White pills in the lower left name the example ("Example 2 | Processing PDFs"), the presenter rides along in a rounded card at the right edge, and each chapter opens with a black-and-white wedge wipe and a condensed title that sweeps in. Dark mono title cards (numbered cards, bars, a row of circles counting up) sum up each idea. It suits 10 to 25 minute tutorials and product walkthroughs that have to stay easy to follow.

> **Credit.** This style is inspired by [Learn 80% of Claude in Under 20 Minutes](https://www.youtube.com/watch?v=z9rdrNrkvDY) by Jeff Su. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



**How it differs from its neighbours.** Corner Sweep is also a presenter tutorial, but it lives on bright white cards with a blue corner gradient and bulleted lists; Callout Walkthrough lives on the real screen, on a near-black stage, and its signature is the dim-and-box callout. Studio Screencast is a plain screen-first recording with no callout system, chapter openers or title cards.

## At a glance

| | |
|---|---|
| **Good for** | Tutorials, product demos and how-to walkthroughs of software, 5 to 25 minutes, with chapters. Course-style explainers where the presenter builds trust. |
| **Not good for** | Short punchy promos, brand films, thought leadership with no screen to show, anything shorter than about 3 minutes. |
| **Best audience** | People learning a tool: knowledge workers, marketers, operators and small-business owners on YouTube. |
| **Pros** | Very easy to follow: the viewer always knows where to look. Chapter openers and pills make a long video feel organised. Cheap per minute once you have recordings, apart from the face. |
| **Cons** | Lives or dies on clean screen recordings. Many callouts to time to the voice. The face is the biggest cost, and long videos need a lot of it: pick the face amount with care. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/callout-walkthrough
```

Then open and look at every image in `styles/callout-walkthrough/reference/` and pull a few frames from `styles/callout-walkthrough/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|---|---|---|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, lip-synced to the voice-over, for the face amount I picked in stage 1 (see "Presenter") | Leave the face out: the hook uses a still of me or my logo, chapter gaps get a title card, and there is no face card. The video loses the talking-to-camera trust the style is built on. Or film yourself |
| Callouts, pills, title cards, chapter openers and every word | **Code: Python with Pillow and NumPy**, using `kit/callout.py` (drawn per frame at 30 fps, composited over the recordings) | Required, free |
| Screen recordings | **My own screen recordings** of each step (1920x1080 or larger), cursor visible | Required for promo and product demo. For an explainer in the general vibe, generic screens built in code (`kit/demo.py` `generic_app`) |
| Zooms, speed-ups and assembly | **ffmpeg** | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. HeyGen gets this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Sound effects | The set in `sounds/`: click, highlight, pill, card, tick. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Fonts | Inter, JetBrains Mono, Oswald (free, Google Fonts) | Free. `kit/callout.py` falls back to Inter Bold if Oswald is missing |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** product demo, explainer (including tutorials), promo.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Product demo | A screen recording of every step shown, in order, 1920x1080 or larger, cursor visible | Logo; the product's accent colour |
| Explainer | Screen recordings of the steps if I want to show my own product; otherwise none | Logo |
| Promo | Two to four screen recordings of the key features (1920x1080+), and a logo | A call to action and URL for the end |

**General vibe (no screenshots):** An explainer can use the general vibe: generic, unbranded app windows built in code (a sidebar, a file list, a prompt box, as in `kit/demo.py`) stand in for real screens, and the callouts point at them. A product demo or promo always needs my real recordings.

**Does not make:** Thought leadership and testimonial (it is built around a screen being used), and social short (the callouts are too small to read on a phone and the style needs minutes to breathe). Suggest a style from `styles/index.md` that does.

## Presenter

This is a face-led style, and that changes how it is made compared with a screen or graphics style:

- **The videos are long and the face carries them.** In the source the presenter is on screen, full frame, about 30 percent of the time, and rides along in a face card over about a third of the screen steps on top of that. Faces are what make a 15 minute tutorial feel like a person teaching, so the face is never just an intro and outro.
- **The face is the most expensive part.** Every second of face, full frame or in the face card, is a second of HeyGen render. In stage 1, offer these amounts (they match the 10, 20, 30 percent or whole-video choice in "Start here") and give the rough cost of each: check HeyGen's current per-minute price for Avatar 6 at 1080p, then cost = face minutes x price.

  | Amount | What it looks like | Face minutes in a 15 min video |
  |---|---|---|
  | **Light** (about 10%) | Face in the hook and the close only. Chapters open on title cards; no face card over screens | about 1.5 |
  | **Medium** (about 20%, recommended) | Face in the hook, one short spot (5 to 10 s) after each chapter opener, and the close. Face card only on the two or three most important screen steps | about 3 |
  | **Heavy** (about 30%) | Like the source: face full frame between most screen steps, explaining why each step matters, plus the face card on about a third of screen steps | about 4.5 to 5 |
  | **Whole video** | Face card on every screen step and full frame between them | 15 |

  Never render more face than I picked. If my script needs more face than the amount allows, move lines to screen steps or title cards, and tell me.
- **One render, cut many ways.** Render the face once per spot group from the same voice-over audio (HeyGen lip-syncs to it), then cut both the full-frame spots and the face-card spots from those renders. Render only the seconds the edit uses, not the whole voice-over.
- **Framing.** Full frame: chest up, centred or a little left, eyes about a third down, on my HeyGen background. If my twin has no set, ask HeyGen for a warm home office (slatted wood wall, a shelf, soft key light) and keep it the same all video. Face card: the same render cropped to a portrait (head and shoulders), about 12 percent of the frame wide, at the right edge.
- **Cuts in and out of the face.** Show the face within the first 10 seconds. Cut into and out of the face on a settled frame (mouth closed or mid-word, no blink, no head turn mid-cut), and leave the face the moment its speech ends: measure the end of speech on the audio, not from word timings.
- **Screen-share heavy.** This style is screen-share heavy: tell me in stage 1 it works best with my screen recordings or screenshots.

## Reference images

This style was added from a creator's 19 minute YouTube tutorial. The example is a 44 second reel cut from it; `reference/frames/` holds 17 frames taken from across the whole video, one per editing move, so the long middle and the face-led parts are covered, not just the opening. `kit/demo.mp4` is a 14 second demo made only from this style's code (no real product or person), which shows how the kit draws each move.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the split-screen hook, numbered cards, a chapter opener, a callout with pills, the presenter, the circle counter and a push-in | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel | Check every still against them |
| `reference/frames/` | 17 finished frames from across the full 19 minutes, named by move: `01-hook-split`, `02-numbered-cards`, `03-bar-compare`, `04-text-highlight-box`, `05-big-chapter-opener`, `06-wedge-wipe`, `07-outline-title-sweep`, `08-chapter-title`, `09-callout`, `10-pills-prompt-typing`, `11-chapter-title-over-set`, `12-fast-forward`, `13-rgb-glitch`, `14-face-card`, `15-presenter`, `16-counter-circles`, `17-lens-bulge-lower-third` | The target for each move: type size, colours, where things sit, how little text there is. Open the one for the move you are building |
| `kit/demo.mp4` | 14 s, code only: hook, numbered cards, chapter opener, a screen with pills, a callout and the face card, RGB glitch, fast-forward, circle counter, with the style's sounds | Shows what the kit functions draw and how they are timed |

The video in `examples/preview.mp4` is the source of truth. Where a frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame and the reel come from another creator's video. Never put them, their words, their logo, their face, their set, their product or their movie clips in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920): the screen step fills the top 60 percent, cropped to the area that matters and pushed in further; the face sits under it in a wide rounded card; callouts, captions and pills grow 1.5 times; title cards stack their cards in one column. For 4:5 (1080x1350): the 16:9 layout with the screen cropped to its middle 80 percent and the face card in the lower right. Sizes below are for 1920x1080; scale them with the short side.
- **Three worlds, taking turns.** (1) The *presenter* full frame. (2) *Screen steps*: my recording as a rounded window on a near-black stage. (3) *Dark title cards* and *chapter openers*. In the source, by time: screens about 55 percent, presenter about 30 percent, dark cards and openers about 15 percent.
- **Presenter shot.** Chest up, warm, bright home office (slatted wood wall, shelves, a microphone on an arm), soft key light. No graphics on the presenter, except for the hook and, rarely, a big two-line takeaway caption.
- **Split-screen hook (first 8 to 10 s).** Left half: a warm panel `#EDE6DF` with three or four option words stacked (Inter Regular, about 62 px, grey `#7F8494`) and a small logo top left. Right half: the presenter. As the voice names each option, it lifts into a white rounded pill `#FAF8F4`, turns near-black `#111111` and grows to about 1.3 times; a round green tick `#22A64A` or red cross `#D6303A` pops in beside it; for the "which one?" moment, coral question marks `#D65E49` scatter round the word.
- **Stage for screen steps.** Near-black `#0F0F0F` with faint scattered dots and small plus signs. The recording sits in a window with rounded corners (about 20 px) and a soft black shadow, about 86 percent of the frame width. Sometimes the window bows slightly like a lens (`bulge` in the kit) as it moves in or out.
- **Callout (the signature move).** Everything except the target dims to about 55 percent black and softens (a 2 to 3 px blur). The target stays sharp inside a yellow rounded box `#E2B015`, 3 to 4 px line, 12 px corners. A yellow dot sits on the box's lower-right corner, and a thin yellow line runs from it to a white caption card (8 px corners) with one line of dark Inter Regular, about 30 px: a plain note about what we are looking at ("100+ files, a mix of PDFs and images"). A lighter version, the *highlight box*, is just the yellow box round a block of text in the screen with no dimming and no caption.
- **Pills.** Lower left, two white rounded labels side by side with a thin dark outline and black Inter Regular text, about 28 px: the example number and its name ("Example 2" | "Processing PDFs"). They stay up for the whole example.
- **Face card.** The presenter in a rounded portrait card (about 12 percent of the frame wide, 1.45 times as tall), at the right edge, half over the window, with a soft shadow.
- **Fast-forward mark.** When footage is sped up, a big solid black double triangle (about 40 percent of the frame wide) sits in the middle of the screen while it runs.
- **Dark title cards.** Stage `#0F0F0F`. A title in JetBrains Mono Bold capitals, about 34 px, wide letter spacing, top centre, sometimes with a small icon before it. Under it one of three builds: numbered cards (`#181818` with a `#2C2C2C` edge, numbers `01`, `02` in orange `#C88A2D`, two placeholder lines or a short label); bars (two or three labelled bars growing to compare); or a row of outlined circles 1 to 10 filling orange with a counter under them ("STEP 4 / 10").
- **Chapter opener.** A black-and-white zig-zag wedge wipe, then the chapter name in Oswald Bold capitals, outlined, large and tilted, sweeping in and settling centred, then filling white (about 80 px), with a small blue line `#1A5FB4` underneath ("CHAPTER #2"). The long version shows the presenter set inside a big dark triangle behind the title. A once-per-video *big opener* for a major section adds a white rounded icon tile, a huge Oswald title, a gold `#F2B41D` sub-line and thin gold diagonal lines.
- **Lower third.** Once or twice a video: a black slanted label with white Oswald capitals bottom centre ("LINK BELOW").
- **Colour.** Mostly neutral: warm off-white panel, near-black stage, whatever is inside my screens. Accents only: callout yellow, card orange, chapter blue, tick green, cross red. If I gave a brand colour, it replaces the orange (numbers, counters); the callout stays yellow so it reads as a pointer.

### On-screen type (set in code)

- **Fonts:** Inter (captions, pills, hook words), JetBrains Mono Bold (title cards, numbers, counters), Oswald Bold (chapter openers, lower thirds). All free, Google Fonts.
- **Sizes (1920x1080):** hook words about 62 px, active word about 82 px; mono titles about 34 px with letter spacing of about 6 px; card numbers about 28 px; captions about 30 px; pills about 28 px; chapter title about 80 px, its sub-line about 38 px; circle numbers about 18 px.
- **How much:** one caption at a time, at most about eight words. Pills stay up for the whole example. Never write over the presenter except in the hook.

## Motion and pacing

- **Rhythm.** A cut about every 5 seconds on average (median 2.8 s: fast runs of 1 to 2 s cuts around transitions, then 6 to 15 s holds while a step plays). In the source, 224 cuts in 19 minutes, never fewer than 5 a minute.
- **Video shape** (a 15 to 20 minute tutorial):

  | Part | What happens |
  |---|---|
  | 0 to 10 s | Split-screen hook: options get ticks and crosses, the one the video is about gets the question marks |
  | 10 to 20 s | Dark title card listing the chapters as numbered cards, built one by one |
  | 20 s to 1 min | Presenter (with a little behind-the-scenes or screen); a bar-compare or similar title card for the core idea |
  | Each chapter, 2 to 4 min | Chapter opener; a few seconds of presenter; then 1 to 3 examples. Each example: pills slide up, the screen plays, one to four callouts, sped-up waits with the fast-forward mark, presenter between steps or in the face card. Optional title card (circle counter) to sum up |
  | Last minute | Presenter close; a lower third for a link if I have one |

- **Callout timing.** Dim and soften over 0.4 s; the yellow box traces round the target from its top-left corner (0.2 to 0.45 s); the dot lands and the line runs to the caption (0.45 to 0.6 s); the white caption card wipes open left to right (0.55 to 0.75 s); its letters type in at about 45 a second. Hold for as long as the voice talks about it (3 to 6 s), then fade out over 0.25 s. Time the box so it is fully drawn on the word that names the thing.
- **Push-in.** Slow, eased crop-zoom toward the action (to about 1.1 to 1.3 times), and back out at the end of the step. Into a prompt box or code, a deeper push (2 to 2.5 times) while text types in.
- **Pills** slide up from below the frame in 0.35 s, the second 0.08 s after the first, and leave with the example.
- **Face card** slides in from off the right edge in 0.35 s, usually as the screen arrives, and slides out when the face stops speaking.
- **Fast-forward.** Dead time (loading, Claude thinking, long typing) plays at 2 to 4 times speed with the fast-forward mark popping in (0.15 s, a little overshoot) and gone at the cut.
- **Screen to screen.** Either a hard cut, or the RGB glitch: 3 to 5 frames where the frame scales up a little and the red, green and blue channels split sideways and blur.
- **Chapter opener timing.** Wedge wipe 0.55 s (teeth crossing bottom to top, black then white); outlined title sweeps in from the right, tilted about 9 degrees and twice the size, settling in 0.3 s; it fills white at 0.85 s; a thin blue slash passes; the sub-line rises at 1.0 s. Hold 1 to 3 s.
- **Title cards.** Items build about a third of a second apart (cards rise and fade in over 0.35 s; circles fill in 0.2 s each, in time with the voice counting), the counter ticks with them.
- **Hook timing.** One option every 0.6 to 1 s, in time with the voice; the tick or cross pops 0.3 s after the word lifts (0.28 s with a small overshoot); question marks pop one by one, 0.05 s apart.
- **Speaking pace.** Estimated from the video, not measured: a brisk, energetic teacher, about 160 to 175 words a minute, with short pauses before each instruction. Bill at normal speed lands a little slower; that is fine.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, one take for the whole script. Friendly teacher; slow down on each instruction ("click here, then here"). Tell me which voice you are using when you show the script.
- **Music:** `sounds/music.ogg`, a soft, low bed. About 24 LU under the voice; it almost disappears during instructions and lifts about 6 dB on title cards and chapter openers. No music under the presenter's close.
- **Sound effects:** small and sparse. This style lives on the voice: effects only mark a graphic arriving or a scene change, about two to four in 10 seconds of graphics and none under plain presenter shots. Put each effect's loudest point on the frame its move lands.

| File | Lands on | Level (with voice at -16 LUFS) | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `click.ogg` | A click in the recording; a hook word lifting into its pill | about 22 dB under the voice | "soft short mouse click" |
| `highlight.ogg` | The callout box finishing its trace | about 22 dB under | "gentle UI select blip, 0.1 s" |
| `pill.ogg` | Each pill and the caption card arriving; a tick or cross popping | about 20 dB under | "small soft pop" |
| `card.ogg` | The cut into a title card, the wedge wipe of a chapter opener, an RGB glitch | about 20 dB under | "soft UI switch, 0.2 s" |
| `tick.ogg` | Each numbered card or circle building (one per item) | about 24 dB under | "tiny wooden tick" |

- **Mix:** voice normalised to about -16 LUFS; effects and music at the levels above; then the full mix to -14 LUFS with a true peak of -1.5 dB. `kit/mix.py` shows the pattern (its demo has no voice, so the music sits higher there).

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph, at about 155 to 165 words a minute for the target length (a 15 minute video is about 2,400 words).
2. Mark every line with its world: FACE (full frame), SCREEN (which recording or generic screen, and what happens), CARD (which title card) or OPENER. Count the FACE seconds, plus SCREEN lines with the face card, and keep them inside the face amount I picked.
3. Open with the split-screen hook: name three or four options and mark which one the video is about. Then a numbered-cards title card listing the chapters.
4. One chapter per feature. In each: opener, one or two FACE lines on why it matters, then examples. For each example give the pill text, then one instruction per sentence, and mark which words each callout lands on and what its caption says (at most eight words).
5. Close on FACE with the one thing to try first.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. Check every SCREEN line has a recording from me (or is general vibe); list any that are missing and wait.
2. Shot list (`storyboard.md`): each shot's line, world, recording and time range, push-in target, every callout (target box, caption, word it lands on), pills, face card on or off, speed-up, transition, and the sound on each move.
3. Cost: HeyGen face minutes x price for the amount I picked, plus the voice. Tell me the total.
4. Stills: one per shot at the video's size, drawn with `kit/callout.py` over a frame of the recording (`hook_split`, `numbered_cards`, `bar_compare`, `counter_circles`, `chapter_opener`, `screen_window`, `push_in`, `callout`, `pills`, `face_card`, `fast_forward`, `lower_third`). Before the face is rendered, use a still of my twin from HeyGen in the face shots.
5. Compare each still with the matching file in `reference/frames/`: one callout at a time, the box hugs the target, the caption is short, pills in the lower left, the stage near-black.
6. Lay them out as one numbered sheet with the line and the move under each.

Then stop and wait for my yes.

### Stage 6: the final video

1. **Voice.** Generate the whole voice-over with Bill and word timings.
2. **Face.** Cut the voice-over into the face spots the storyboard marks (full frame and face card), send each to HeyGen with my twin at 1080p, and download them. Measure where speech ends in each clip from the audio.
3. **Screens.** Cut each recording to its line; speed dead time up 2 to 4 times (ffmpeg `setpts`), never slow anything down; keep the cursor visible.
4. **Graphics.** Draw every frame at 30 fps with `kit/callout.py`: hook, title cards and openers full frame; for screen steps, `screen_window` then `push_in`, then `callout` (map the target box through the push-in, as `kit/demo.py` does), then `pills`, `face_card` and `fast_forward`. Draw each graphic at the final size every frame from float positions; never scale a finished picture of text up or down.
5. **Assemble** the frames with the face spots and the screen frames in script order, add the transitions (hard cut, RGB glitch, chapter wedge), then the sounds and music with `kit/mix.py`'s pattern.
6. **Watch every callout at full size**: each box must sit exactly on its target for its whole time on screen, including through push-ins.
7. **Deliver** one MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost and anything that differs from the storyboard.

## Do's and don'ts

- Do box exactly the thing the voice names, fully drawn on the word that names it, and dim everything else.
- Do keep one callout at a time, with a caption of at most eight plain words.
- Do keep the pills up for the whole example so the viewer knows where they are.
- Do open every chapter with the wedge-wipe opener, and give each chapter at least one short face spot.
- Do speed up every wait (loading, thinking, long typing) with the fast-forward mark; never leave dead time.
- Do keep the face inside the amount I picked, and cut in and out of it on settled frames.
- Don't put graphics over the presenter outside the hook, or more than one big takeaway caption per video.
- Don't use more than the five accents (yellow, orange, blue, green, red), and never colour the callout box with my brand.
- Don't use movie clips, memes or anyone else's footage, logo or product; don't copy the inspiration's set, face, words or chapter names.
- Don't hold a still screen with only a slow zoom: something on the screen must move.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video (a callout, a title card, a chapter opener) look like the same series as `reference/frames/09-callout.jpg`, `02-numbered-cards.jpg` and `08-chapter-title.jpg`, without any other creator's face, set, product or words.
- Every screen step has a callout, a highlight box or a push-in that shows where to look, and no callout drifts off its target during a zoom.
- Every chapter opens with the opener, and every example has its pills.
- The face amount matches what I picked (add up the face seconds), the face shows in the first 10 seconds, and it leaves the moment speech ends.
- Every on-screen word is spelled right and lands with the voice.
- No caption or pill is cut off or too small to read at the video's size.
- The voice is clear over the music and the effects for the whole video; the mix is -14 LUFS with a true peak of -1.5 dB.
- The final file plays from start to end with sound.
