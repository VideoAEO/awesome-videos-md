# Dusk Lounge video style

A long, face-led explainer with a documentary feel. A presenter sits cross-legged on a chair in a warm living room at dusk, violet and blue light washing the wall behind, filmed like an interview from two angles. About half of the video is the face. The other half cuts away to frosted-glass graphics floating on violet, cyan and teal gradients (giant letter tiles, glowing teal icons, a prompt box that types, a ring of letters), a frosted 3D chapter stack on white, and short warm stock clips with frosted speech bubbles. Key lines arrive as a word-by-word caption, one word boxed in bright blue. It suits 8 to 20 minute thought leadership and big-picture explainers that should feel calm, premium and personal.

> **Credit.** This style is inspired by [You're Not Behind (Yet): Learn AI Agents in 13 Minutes](https://www.youtube.com/watch?v=P5sKKnWCvzk) by Sandeep Swadia. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Long thought leadership and big-picture explainers (what a trend means, how to think about a new tool, a framework in three to five parts), 8 to 20 minutes, a course lesson, and testimonials filmed as interviews. |
| **Not good for** | Step-by-step software tutorials (screens are stylised, not real), product demos, fast social shorts, anyone who does not want their face in the video. |
| **Best audience** | Professionals and leaders: executives, managers, consultants, educators, founders who write. Documentary taste. |
| **Pros** | Feels like a high-end documentary. The face builds trust over a long video. Frosted graphics are calm and modern and are all drawn in code (`kit/`), so they cost nothing. The chapter stack keeps a long video easy to follow. |
| **Cons** | The face is the expensive part and this style uses a lot of it: pick the face amount with care. Needs many graphic beats (one every 20 to 30 seconds) and some stock footage. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/dusk-lounge
```

Then open and look at every image in `styles/dusk-lounge/reference/` and pull a few frames from `styles/dusk-lounge/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Every graphic beat, caption and word on screen | **Code: `kit/dusk.html` rendered in headless Chrome by `kit/dusk.py`** (Playwright). Frosted glass is a real CSS `backdrop-filter` blur over the gradient | Required, free |
| Presenter face | **HeyGen**: my own digital twin (Avatar 6, 1080p, 4K if the plan has it), only for the face amount I picked in stage 1 | No free route gives the same thing. Without HeyGen, film yourself on a phone in a warm room with a violet lamp behind, or pick a graphics-led style from `styles/index.md` instead. Never fake the face with a still photo |
| Soft 3D illustrations (a robot, a glowing head, a stack of gears), at most one per chapter | **OpenArt** (or a similar image tool): "soft glossy 3D illustration, pastel pink and white, rounded, on a plain cyan background, studio light, no text" | Leave them out and use teal icon tiles from `kit/` |
| The 3D chapter stack | Code (`stack` beat in `kit/dusk.html`, CSS 3D) | Already free. **Blender** only if you want real thick glass with refraction |
| Stock clips (people at work, offices, cities, nature, archive film) | Free stock video from Pexels or Pixabay, with the licence noted | Skip them and use more graphic beats |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. The same audio drives the HeyGen face so the lips match | Record the script yourself, or any text-to-speech. Get word timings with Whisper |
| Sound effects | The set in `sounds/`: whoosh, tap, word, rise. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Mix | `kit/mix.py` (voice, music, effects, loudness) | Free |
| Assembly | ffmpeg, Manrope (in `kit/fonts/`, SIL Open Font License) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters, because the face carries this style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** thought leadership, explainer (including tutorials that explain ideas rather than click paths), promo as a brand film, testimonial.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Thought leadership | A HeyGen digital twin of me, or my own filmed footage (1920x1080 or larger, seated, warm room) | Logo; figures with their sources; a photo of my real room to match the set |
| Explainer | The same face source | My own screenshots (1600 px wide or larger), shown inside a rounded frosted frame on a gradient |
| Promo (brand film) | The face source, a logo, and two to four product screenshots (1600 px wide or larger) | Footage of the team or office |
| Testimonial | Real filmed interview footage of the customer, seated, 1920x1080 or larger, at least 2 minutes, their name and role. The customer is never a HeyGen avatar | B-roll of their workplace |

**General vibe (no screenshots):** thought leadership and explainers need no screenshots. Product screens are redrawn as simple frosted cards in code: a prompt box that types, a short list, a pair of labels. A promo needs my real screenshots; a testimonial needs real interview footage.

**Does not make:** product demo (the screens are stylised, never real step-by-step) and social short (a calm, long-form interview rhythm). Suggest a style from `styles/index.md` that does.

## Presenter

This is a **face-led** style. In the source the presenter is on screen about **53 percent** of a 13 minute video, in long stretches of 5 to 20 seconds, and the face share grows toward the end (about half in the first two minutes, over 80 percent in the last two). Graphics, captions and stock clips sit between and on top of the face. Because every second of face is a HeyGen render, the face amount is the biggest cost of the video, so it is always my choice. When "Start here" asks how much of the video should show the face, offer these four instead of the general list there, with the rough cost of each for my length (face minutes times HeyGen's current price per minute; check it with HeyGen, do not guess):

| Face amount | Share | How the video is built | Notes |
|---|---|---|---|
| **Light** | about 20% | 4 to 6 face spots of 8 to 15 s: the open, each chapter start and the close. Everything else is graphic beats and stock clips with the voice over them | Cheapest. Reads more like a graphic explainer with a host |
| **Medium** (recommended) | about 35% | A face spot of 10 to 20 s at every chapter start and every big claim, captions and corner labels on top | Keeps the interview feel at about two thirds of the source's cost |
| **Heavy** | about 55% | As the source: the face is home base, graphics are short cutaways (3 to 6 s) | Closest to the source. Most expensive |
| **Whole video** | 100% | The face never leaves; every graphic is an overlay on the face (captions, side labels, icon tiles, big words) | Only for short videos (under 3 minutes) or if I insist |

Rules for every amount:

- **The first face spot is in the first 5 seconds** and lasts at least 5 seconds: the video opens on the presenter with the caption of the opening line.
- **Two angles from one render.** Render each spot once in 4K if the plan allows (or 1080p) with the presenter framed wide and off-centre; cut the *close angle* as a 1.5 times crop toward the face. Switch angle on sentence breaks, never mid-sentence, and at most every 6 to 10 seconds.
- **Framing.** Wide: knees to just above the head, presenter in the right or middle third, room visible on both sides. Close: chest up, three-quarter profile feel, room soft behind. Leave the empty third free for overlays.
- **The face leaves when the speech ends.** Measure the end of speech on the audio, then cut on the next sentence break.
- **Never more face than I picked.** Count the face seconds in the storyboard and in the final cut, and tell me both.
- **Set.** If HeyGen offers a background, use a warm living room at dusk with a violet light on the wall; if my twin has its own background, keep it and grade it toward "Look" (warm skin, violet-blue wall). Never put the twin on a flat colour.
- This style is **not screen-share heavy**: screens are rare and always framed on a gradient.

## Reference images

This style was added from a 13 minute YouTube explainer (13:09, 16:9, 720p). Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from it (its first 20 seconds, then one moment per editing move), and the reference frames are taken across the whole video, because a long face-led video shows its key moves spread out, not in the opening.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | The 44 second reel, with its own voice and sound | Watch it first, start to end, for the pacing and how the face and graphics take turns. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel (`01` to `06` at 2, 12, 23, 29, 35 and 41 s of the reel) | Quick check of the opening look |
| `reference/frames/` | Seventeen frames from across the full video, named by move (see the table in `reference/README.md`): the wide and close face angles, a caption, corner labels, a big word and an icon tile on the face; giant letter tiles, a versus pair with a 3D illustration, prompt boxes, the worker network, the 3D chapter stack, a letter ring, the icon list, a pill joined to a card, a strike-through, and stock clips with speech bubbles and a quote | The target for every beat: type size, colours, glass, where words sit, how little text there is |
| `examples/kit-beats.jpg` | One still of every beat drawn by `kit/` (overlay beats shown on a dark stand-in for the presenter) | What the free code gives you before you adapt it |

The video in `examples/preview.mp4` is the source of truth for motion; `reference/frames/` is the source of truth for each beat's look. Where they differ, go by the frames for layout and the video for timing.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their face, their set or their logo in a video. Build the graphics with `kit/` and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920): presenter centred and cropped to chest up, captions in the lower quarter at 80 percent of the 16:9 size, graphic beats keep their 1920x1080 layout scaled to the width and centred, with the gradient filling above and below (`kit/dusk.py --size 1080x1920` does this). For 4:5 (1080x1350): crop the face shots to the middle; graphic beats scale to the width the same way. Stills and finished frames at the video's size: 1920x1080, 1080x1920 or 1080x1350.
- **The room (face shots).** A warm living room at dusk: a low cream sofa with mustard cushions, a tall plant on one side, framed art on the wall, a lamp. The back wall is washed in deep violet-blue light (`#3A2C8C` to `#5B3FB8`), with a cooler blue spill (`#2D4BD8`) at one edge; the presenter's face and hands are lit warm and soft from the front. Shallow depth of field: the room is soft, the face is sharp. Casual clothes (a dark zip jacket over a plain tee). The presenter sits cross-legged on a wooden chair or the sofa, hands moving while talking, eyes just off the lens like an interview.
- **Gradient stages.** Every graphic beat sits on a smooth, never-flat gradient, from four families (`kit/dusk.html`): *violet* (radial, lavender `#A98EBA` top-left to deep violet `#5E2E86` and `#4A2470`), *cyan* (`#4FC3E8` to `#7BCEE5` to lilac `#B58CD8`), *dusk* (`#7D6FB0` to `#5A3C8C`) and *teal* (`#3FA7A8` through slate `#5E7F98` to orchid `#C56FD6`). Faint circuit traces (`rgba(220,200,255,.22)`) only behind networks of icons. Violet is home; use the others for variety, one per beat.
- **Frosted glass.** White at about 18 percent over the gradient with a real 22 px background blur, a 1.5 px white edge at 55 percent, a soft white outer glow and a faint top highlight. Corners about 28 px on cards, 22 percent of the size on square tiles, fully round on letter circles. Glass never sits on a flat colour, because the blur needs something behind it.
- **Teal glow.** The one bright accent: teal-cyan `#3FD6C6` to `#5EE6F0`, used for icons inside tiles, the worker circles, glowing end dots and highlighted chapters. Things that are "active" glow teal; everything else is white glass.
- **Blue key box.** In a caption or quote, one or two key words sit in a solid sky-blue box `#2FB6E0` with white text. The only coloured text in the style.
- **Magenta pill.** At most once a chapter: a solid magenta pill (`#E0309A` to `#C0207F`) for the one subject of a diagram ("An agent", "One video"), joined by a dotted line to a frosted card.
- **Red strike.** When the voice corrects a belief, a red `#E5484D` bar strikes through the wrong words and the right words follow.
- **3D chapter stack.** On a white-to-light-grey stage: thick translucent slabs (one per chapter) stacked on a grey tray, seen from above at an angle, each with a small grey line icon, the chapter title and an arrow. The current chapter lifts and turns teal. It returns at every chapter start.
- **3D illustrations.** Rare, soft and glossy: a pink-and-white robot, a glowing anatomical head, gears. On cyan or violet, with a two-line caption under each.
- **Stock clips.** Warm, real people at work (meetings, laptops, phone calls), cities, nature, and black-and-white archive film for history. Graded warm to match the room, or left black and white for archive. Frosted speech bubbles or pills can float over them.
- **Screens.** Rare. A real screenshot sits in a rounded white frame with a soft shadow on a cyan-to-lilac gradient; never full screen.

### On-screen type (set in code)

- **Font:** Manrope (free, in `kit/fonts/`) for everything. SemiBold for captions and labels, Bold for letter tiles.
- **Sizes (1920x1080):** caption 58 px; big word beside the face 76 px; quote 56 px; corner label chips 36 px with list lines 30 px; letter tiles 260 px with the word under at 64 px; card and pill text 44 to 46 px; small tile labels 22 to 26 px.
- **Captions** are not subtitles. They appear for the opening line and for the key line of each idea (about one in four sentences), four to eight words, bottom left (96 px from the left, 118 px up), white with a soft dark shadow. Words arrive one at a time on the voice; upcoming words wait dim, not hidden.
- **On the face,** words only go in the empty third: a big word or two at mid-height, corner label chips at the top with two or three short lines under each, or one small frosted icon tile with a label.
- Sentence case everywhere. No more than eight words on screen at once, except a quote (two lines) or a prompt box.

## Motion and pacing

- **Shot length.** Scene detection on the full source: 228 cuts in 13:09, so a new shot every **3.45 s on average** (median 2.7 s). Face stretches run 5 to 20 s; graphic beats 2.5 to 6 s; stock clips 1.5 to 3 s, often in runs of two to four. The pace is quicker in the opening (a cut every 2.9 s in the first two minutes) and in the "how to" stretches, and slowest in the closing two minutes (a cut every 6.7 s, mostly the face).
- **Speaking pace.** About 150 to 160 words a minute, by ear and from the cut rhythm (not transcribed). Calm, with short pauses before big lines.
- **Arrive.** Everything enters the same way: fades in, rises about 24 px, scales from 92 to 100 percent and sharpens out of a 10 px blur, in 0.45 to 0.55 s with an ease-out. Items in a group follow each other 0.15 to 0.35 s apart. Nothing bounces except the glowing end dots (a small overshoot).
- **Drift.** Every graphic stage pushes in slowly, 2 to 3 percent over the beat, so nothing is ever still. Face shots do not move (the angle cut does the work).
- **Lines draw.** Dotted connector lines grow from one end to the other in 0.4 to 0.5 s, after the first item lands and before the second.
- **Letter tiles slide.** Giant tiles slide sideways one tile per 1.2 to 1.5 s with an ease in-out and a short hold; the word under the centre tile fades in as it arrives and out as it leaves.
- **Typing.** Prompt boxes type at about 38 letters a second with a caret.
- **Highlight in turn.** In a network or ring, one node at a time glows brighter, about every 0.6 to 0.7 s, in time with the voice naming it.
- **Stack.** Slabs rise into place from below one after another (0.12 s apart), then the current chapter lifts and turns teal; the whole stack turns a few degrees over the beat.
- **Cuts.** Hard cuts between face, graphics and stock. Into a gradient stage, a soft 6 to 8 frame blur dissolve is allowed. No wipes, no spins, no zoom transitions.

**What the reel in `examples/preview.mp4` shows** (the source's first 20 seconds, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 2.5 s | The seated presenter; the opening caption builds word by word at the bottom |
| 2.5 to 6 s | A chat box typing on white, an answer appearing |
| 6 to 7.5 s | Stock shots |
| 7.5 to 11 s | Presenter, then a frosted menu on violet with a cursor clicking |
| 11 to 15 s | Two teal icon tiles on violet with a dotted line and "vs" |
| 15 to 20 s | Presenter with a caption; meeting stock shots with huge white capitals |
| 20 to 25 s | Teal word pills over a frosted card |
| 25 to 30 s | The worker network around a glowing chip on a circuit gradient |
| 30 to 35 s | The presenter talking |
| 35 to 40 s | The frosted 3D chapter stack on white, then the presenter |
| 40 to 44 s | The presenter from the close angle with a caption |

**How a 10 minute video is laid out** (Medium face amount; a pacing model drawn from the source):

| Time | What happens |
|---|---|
| 0:00 to 0:20 | Face (wide) with the opening caption; two or three stock clips that show the problem; one big word |
| 0:20 to 0:40 | Back to the face; the chapter stack lists every chapter once |
| 0:40 to 2:30 | Chapter 1: face spot, then three or four graphic beats (versus pair, letter tiles, prompt box), a corner-label beat on the face, a stock run |
| 2:30 to 2:40 | The chapter stack again, chapter 2 lit |
| 2:40 to 8:30 | Chapters 2 to 4, the same pattern: each opens on the face and the stack, has one diagram (network, ring, icon list or pill and card) and one strike-through or quote |
| 8:30 to 10:00 | The close: mostly face, close angle for the last line, one quote over a slow stock clip, end on the face |

## Sound

- **Voice:** one take for the whole script with ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed (never slowed). Tell me which voice you are using when you show the script, and use another if I name one. Direct it as a thoughtful professor in conversation, not an announcer. Get word timings with it; they drive the captions and every cue. The same file goes to HeyGen for the face.
- **Music:** `sounds/music.ogg`, a soft, emotional ambient bed ("Another August"). In the source the bed sits 15 to 20 dB under the speech between words, so: **-34 LUFS, about 18 LU under the voice**, coming up 6 dB (with 0.8 s ramps) under stock montages and the closing quote, and fading out over the last 1.5 s. Loop it if the video is longer.
- **Sound effects:** small and sparse, because a face-led style lives on the voice. In the source, effects are rare and soft: a breath of air on cuts into graphics, a glassy tick as tiles land. About **one to three effects per graphic beat and none on face shots** (except a caption's first word when it opens a chapter). Never one per word.

| File | Use it for, and exactly where it lands | Level (peak under the voice's peak) | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `whoosh.ogg` | The cut into a gradient stage, a letter tile sliding, the stack turning. Peak on the first frame of the new beat | 18 dB under | "short soft air whoosh, under half a second" |
| `tap.ogg` | A frosted card, tile or letter circle landing; a prompt box arriving. Peak on the frame the item finishes its arrive | 22 dB under | "soft glassy tap, airy, close" |
| `word.ogg` | A big word, a blue key box or a magenta pill appearing; a glowing end dot popping. Once per group | 24 dB under | "tiny soft pop" |
| `rise.ogg` | The chapter stack rising, a network lighting up, the strike bar drawing. Starts with the move, peaks as it settles | 20 dB under | "soft rising UI swell, 0.3 seconds" |

- **Mix** (`kit/mix.py` does all of this from the voice file and a cue list): voice normalised to **-16 LUFS**; music at -34 LUFS with the lifts; each effect's loudest point placed exactly on its cue at the level above; then the whole mix to **-14 LUFS integrated with a true peak of -1.5 dB**. The voice must stay clear over everything.

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph, about 150 to 160 words a minute for the length I asked for.
2. Shape: a bold, slightly surprising opening claim (it becomes the first caption), the stakes, a promise of what the video gives, then three to five chapters, then a short close that lands one memorable line.
3. Mark every line as **FACE** or a graphic beat, by name from `kit/` (caption, bigword, sidelabels, icontile, acronym, versus, prompt, iconlist, ring, pillcard, network, stack, strike, quote) or **STOCK** (say what the clip shows). Keep the FACE share I picked in stage 1 and say the total face seconds at the top.
4. Each chapter opens on FACE plus the `stack` beat, and holds one diagram beat and one strike or quote. Captions go on the opening line and the key line of each idea only.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. List every shot: time, line, type (FACE wide, FACE close, graphic beat by name, STOCK), length, the words on screen, and which sound lands where. Add up the face seconds and check them against my pick.
2. Draw one still per graphic beat at the video's size with `kit/dusk.py`, filling each beat's params with the script's words (`python3 kit/dusk.py demo out/` shows the params for every beat). Overlay beats are drawn with `--alpha` and placed over a frame of my face (a HeyGen test frame, or a photo of me if no render exists yet).
3. Pick the stock clips (Pexels or Pixabay links and licences) and, if I have OpenArt, make the soft 3D illustrations.
4. Compare every still with `reference/frames/`: glass with real blur, the right gradient family, teal only on what is active, words in the empty third, few words.
5. Lay the stills out as a numbered sheet with the line, the move and the sound under each, and the cost: HeyGen face minutes and credits, OpenArt credits, ElevenLabs characters.

Then stop and wait for my yes.

### Stage 6: the final video

1. **Voice.** Generate the whole voice-over with Bill and word timings.
2. **Face.** Cut the voice into the FACE spots (on sentence breaks, with 0.2 s of room either side) and render each spot with HeyGen from my twin, 4K if possible. Cut the close angle as a 1.5 times crop toward the face. Grade warm skin and a violet wall if needed.
3. **Graphics.** Render every graphic beat with `kit/dusk.py` at 30 fps for its exact length, with the caption word times taken from the voice's word timings. Overlay beats (caption, bigword, sidelabels, icontile, quote) render with `--alpha` and go over the face or stock clip in ffmpeg.
4. **Stock.** Trim stock clips to 1.5 to 3 s, grade them warm (or black and white for archive), and add any speech bubbles as overlays.
5. **Cut.** Assemble on the voice: hard cuts on sentence breaks, the angle switch on face stretches, a short blur dissolve into gradient stages where it helps.
6. **Sound.** Write the cue list (each effect's time from the beat timings) and run `kit/mix.py voice.wav cues.json mix.wav`.
7. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC 192 kbps. Watch it through once at full size, run the checks below, and tell me the cost and the final face share.

## Do's and don'ts

- Do open on the face within the first 5 seconds, with the opening line as a caption.
- Do let the face be home base and return to it between graphic beats; switch between the wide and close angle on sentence breaks.
- Do give every chapter the 3D stack, with the current chapter lit teal.
- Do keep glass frosted with a real blur over a gradient, never a flat white box or a flat stage.
- Do keep teal for what is active and blue key boxes for one or two words; everything else is white.
- Do keep effects rare and soft, landing on the frame the item arrives, and never on face shots.
- Don't render more face than I picked, and don't use a still photo as the face.
- Don't put words over the presenter's face or body: only in the empty third.
- Don't caption every sentence; captions are for the key lines.
- Don't show real screens full frame, or step-by-step clicks: screens are framed and rare.
- Don't copy the source's set, face, words, chapter names or logos.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `reference/frames/` (violet-lit room, frosted glass on gradients, teal glow), without the source's face, set, words or logos.
- The face share in the final cut matches my pick within 3 percent, and the first face spot starts in the first 5 seconds.
- Every face cut lands on a sentence break and the face leaves when its speech ends.
- Every frosted card shows real blur over a gradient; teal appears only on active items.
- Captions match the voice word for word and land on it; no caption over eight words; no words over the face.
- Every chapter starts with the stack, and the lit chapter is the right one.
- Every on-screen word is spelled right and nothing is cut off or too small to read on a phone at the video's size.
- Mix: voice -16 LUFS, music about 18 LU under it, effects on their cue frames, final -14 LUFS, true peak -1.5 dB; the voice is clear for the whole video.
- Stock clips have their licences recorded; no real person appears without a licence that allows it.
- The final file plays from start to end with sound.
