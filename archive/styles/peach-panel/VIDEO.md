# Peach Panel video style

A warm, calm, face-led explainer. A presenter talks to camera from a cosy, dimly lit room (a dark wall, a big plant, a lamp, warm low light) for about half the video, with bold white lists, orange ticks, chips and bars writing on beside them. The other half cuts to clean light grey boards with a faint grid: line drawings that fill with flat colour as each part is named, arrow diagrams, line charts, a huge price over a comparison table that fills in column by column, and soft peach panels of dark pill rows with a padlock on the one still to come. The presenter never leaves: on every board they sit in a rounded photo card on the right. Peach section cards with an orange brush underline mark each new part. It suits a careful, trustworthy video that walks a viewer through options and numbers.

> **Credit.** This style is inspired by [Accountant Explains: Never Finance A Car This Way](https://www.youtube.com/watch?v=VqVMKTNOHVA) by Nischa. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Long explainers (8 to 20 minutes) that compare options, walk through real numbers or answer a money, legal, health, property or career question step by step. Thought leadership with clear, practical advice. Short 9:16 cut-downs with the face and one list or bar. |
| **Not good for** | Software demos (no screen layouts), hype promos, product launches, anything without a person willing to be the face. |
| **Best audience** | Adults weighing a decision: consumers, small-business owners, professionals. Calm, trust-first taste; people who want the numbers, not the hype. |
| **Pros** | Feels honest and expert. The face builds trust; the boards make numbers easy to follow. Every board is plain HTML, so words and figures are exact. One kit draws all 16 building blocks. |
| **Cons** | Face-heavy, so it is the most expensive kind of style to render with HeyGen (pick a lighter face plan to cut that). Slow by design. Tables need care to stay readable on a phone. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/peach-panel
```

Then open and look at every image in `styles/peach-panel/reference/` and pull a few frames from `styles/peach-panel/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Boards, panels, tables, charts, lists and every word | **Code: `kit/peach.html` in headless Chrome** (Playwright), composited with ffmpeg by `kit/render.py` | Required, free |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, only for the face spots in the face plan I pick (see "Presenter (face) plan") | Film myself in a warm room, or pick the "No face" plan. The video loses the trust the style is built on |
| Line drawings (a shop, a house, a laptop) | **SVG line icons drawn in code** (Lucide or Tabler style, or the kit's own paths): black 2 px strokes that draw on, then fill | An image tool is not needed; the drawings must stay simple outlines |
| Cut-out objects beside the face (an iceberg, a product) | **OpenArt** (or a similar image tool): one clean object on plain white, cut out with rembg | A flat SVG shape (the kit has one) |
| Room plate (only for the light and no-face plans) | **OpenArt**: an empty cosy room, dark wall, plant, lamp, warm low light, shallow depth of field, no people | A dark warm gradient (the kit's placeholder) |
| Sound effects | The set in `sounds/`: pop, item, turn, fill. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. HeyGen gets this same audio for each face spot so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python (`pip install playwright pillow numpy`), Poppins (in `kit/fonts/`, free) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | None. The real figures for any table, chart or price shown, with their source | Logo; one photo of any real object that must appear (a product, a building), at least 1200 px wide |
| Thought leadership | None | Logo; any figures, with sources |
| Social short (9:16, 30 to 60 s) | None | Logo |

**General vibe (no screenshots):** every type here already needs no screenshots. If a step must show a website or app, it pops up as a card with an orange outline beside the face (`popcard`), but none is required.

**Presenter:** a face-led style. The face share is my choice (see "Presenter (face) plan"): light about 15%, medium about 40% (recommended), heavy 100% like the source, or no face. HeyGen is the most expensive part, so give me each plan's rough cost for my length before I pick. This style is not screen-share heavy.

**Does not make:** product demo and promo (no screen layouts or product hero shots) and testimonial (no customer voice in this look). Suggest a style from `styles/index.md` that does.

## Presenter (face) plan

The source this style comes from is a 13 min 22 s explainer in which the presenter is on screen the whole time: full frame for about 54% of it (27 stretches, usually about 12 seconds, the longest 50 seconds) and in the rounded card beside every board for the other 44%, with three short peach section cards (about 2%) the only shots without them. A face-led video is long and shows the face far more than a graphics style, so plan the face first: it sets both the cost and the edit.

**Ask me in stage 1 how much face I want**, offering this style's plans below in place of the general percentages in "Start here", with the rough cost of each for my video's length. Check HeyGen's current price per minute of Avatar video at 1080p before you quote; the face minutes are the face share times the length (a 10 minute video: light 1.5, medium 4, heavy 10 face minutes).

| Face plan | Share | Where the face goes | Boards | Good when |
|---|---|---|---|---|
| Light | about 15% | The hook (8 to 15 s), a 4 to 6 s spot at each section change, and the close (10 to 20 s) | No face card: the board sits in the middle of the frame (`"card": "none"`). Lists, chips and bars that sat over the face go over the room plate instead (`"plate"`) | The budget is tight |
| Medium (recommended) | about 40% | Hook, one face stretch per option (8 to 15 s, with bullets or chips over it), the verdict and the close | A live face card only on the boards where my face is rendered anyway: the opening panel, the big table and the final questions panel. Other boards have no card | Most explainers |
| Heavy (like the source) | 100% | About half the video full frame, broken up by lists, ticks and bars | The face card on every board | Thought leadership where the person is the brand; short videos |
| No face | 0% | None | No card; every over-the-face list goes over the room plate | No HeyGen and no camera |

Rules for the face, whatever the plan:

- **Render only the face spots.** Cut the voice-over at the face spans from the storyboard (a board with a live card counts as a face span), send HeyGen only those pieces with 0.3 s of handle each side, trim the handles, and line them up with `kit/facetrack.py`. The voice runs on under the faceless boards.
- **One HeyGen render feeds both shots.** The full-frame face and the card are the same clip: `render.py` crops the middle of the frame (head and shoulders) into the card. Never render a second take for the card.
- **One look for the whole video:** my own digital twin, chest up, centred, eyes to camera, a plain dark top, in a dim, cosy room: a dark grey wall, a big plant to one side, a lamp glowing behind, warm low light, the background soft. If my HeyGen look has a different background, use a look with a room like this or give HeyGen a room photo I own (or an OpenArt room plate) as the background; never another creator's set.
- **Keep the left 35% and the bottom 25% of the face shot clear** of anything that matters: lists and ticks live top left or left, chips and bars bottom centre, stacks and cut-outs on the right third.
- **Break long face stretches with a punch-in**, not a cut away: every 6 to 10 seconds, jump between the normal framing and a tighter one (about 115%, centred on the face) on a word boundary. This is what the source does to keep 12 to 50 second talking stretches alive.
- **The first face spot starts in the first second** (the source opens on the face), and the face leaves the moment a spot's speech ends.

## Reference images

This style was added from a creator's long YouTube explainer. Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move). The kit in `kit/` is our own code and draws every building block.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the hook with an outlined video card and a channel page, a white bullet list beside the presenter, a line-drawn car filling with colour beside the face card, a peach panel of dark pills, a comparison table under a car photo and a price, and a cut-out object beside the presenter | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Eighteen frames from across the whole 13 minute source, from the hook to the close, named by what they show (see `reference/README.md`): the face with a pop-up card, two list headings, number tiles with a padlock, the peach panel, a line drawing filling, an arrow diagram with a round face card, bars over the face, a section card, a line chart, the full comparison table, chips, a cut-out object, a split bar, a budget stack, ticks, a segmented bar, the questions panel and a plain talking shot | The target for type size, colours, where words sit, how little text there is, and how the face is framed at the start, middle and end |
| `kit/` | Working code for all 16 building blocks, a 62 second demo shot list, the renderer, the face-track helper and the mixer | Build with it (see `kit/README.md`) |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face, their set or their channel in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: on boards, the content sits in the left two thirds (x 80 to 1240) and the face card on the right (x 1290 to 1770, y 205 to 865). For 9:16 (1080x1920), the board fills the top half and the face card sits under it, larger and centred; over-the-face lists move to the top. For 4:5 (1080x1350), the board fills the top 60% and a smaller card sits under it. The kit lays out all three from the size.
- **Two worlds, hard cut between them.** The warm room (dark, low-key, warm) and the cool flat board (light grey). Nothing blends them except the face card.
- **The room.** Dim and warm: dark grey-brown wall `#333036`, a big leafy plant on the left, a lamp and a shelf behind, warm low light from one side, a desk edge with a mouse at the bottom left, a shallow depth of field. The presenter centred or a touch right, chest up, in a plain dark top. The room is never brightened.
- **Boards.** A flat light grey `#EDEDED` with a faint 48 px grid (`rgba(0,0,0,.035)` lines), no vignette. Each board has one title: a black pill (white text, a thin white inner border and a dark outer line, about 34 px) with a short grey sub-line in brackets under it, or a plain bold heading (about 54 px, `#111111`). Then one thing: a drawing, a diagram, a chart, a table or a bar. Lots of empty grey around it.
- **Line drawings.** Black 2 px outlines, rounded joins, no shading. Behind the drawing, coloured blocks grow left to right, each one named by a small bold label above it: green `#87BE86`, yellow `#FFD362`, grey `#C0C0C0`. A thin double arrow with a bold label (what the whole bar adds up to) sits under the drawing.
- **Diagrams.** Line icons (a bank, a person, an object) joined by grey arrows with small labels on them; the end object in orange `#FE9200`; an orange curved return arrow with a dot travelling along it. On diagram boards the face card is a circle, top right.
- **Peach panels.** A big rounded panel in soft peach `#F1D6B3` across almost the whole frame, the face card sitting inside its right end. A bold heading top left (about 44 px), then three to five dark pill rows `#2E2E2E` (fully rounded, about 86 px tall) each with a white number circle. The row still to come is lighter grey with a padlock in place of the number; it unlocks when the video reaches it.
- **Tables.** A photo of the object and a huge price (about 150 px, ExtraBold, `#333333`) on top, then a table with a dark header row `#353639` in white, white and `#E7E7E7` zebra rows, thin grey lines, rounded outer corners. The winning (or losing) figures are bold orange.
- **Charts.** Light grey gridlines, a heavy black baseline, the y label turned on its side, plain axis words at each end (the start and the end of the time span). Lines in orange `#FE9200` and red `#F03A2E`, 4 px, drawing on left to right.
- **Split bar.** A grey part (`#A8A8A8`) and an orange part with a white figure inside, a short dark divider between them, small steps under it joined by orange down-arrows, the last step in orange, then a dark question pill.
- **Over the face.** Bold white words with a soft dark shadow, never a box behind them: a heading with "›" bullets top left (a second heading can appear top right); orange tick circles with items on the left; white chips with an orange dot bottom centre; labelled bars bottom centre (orange for the winner, white for the other); a budget stack on the right (grey base, a rust `#E05022` block on top, a dashed line, a white baseline and caption); a segmented bar outlined in white with grey parts and one orange part; a caption bottom centre: a short cause, an orange arrow, a short result; a cut-out object on the right with a label above and below; tiles with numbers and an orange padlock; a card with an orange outline popping up top right.
- **Face card.** The presenter's head and shoulders in a rounded rectangle (radius about 34 px) with a 5 px white border and a soft drop shadow, on the right of every board (a circle on diagram boards). It never moves.
- **Section cards.** A soft radial glow, near-white `#FEFCFA` in the middle to peach `#FFDAAA` at the edges, one bold title in the middle (about 66 px) and an orange brush stroke drawing on under it. No face.
- **Colours.** Grey, charcoal, peach and the warm room, with orange `#FE9200` as the one loud colour; green and yellow only inside line-drawing fills; red only for a cost line; rust only for the top of a stack.

### On-screen type (set in code)

- **Font:** Poppins for everything: ExtraBold for prices, Bold for headings, titles and over-the-face headings, SemiBold for labels and table headers, Medium for pills, bullets and body.
- **Sizes (1920x1080):** pill titles about 34 px; board headings about 54 px; prices about 150 px; panel heading 44 px, pill rows 32 px; table headers 22 px, cells 24 px; over-the-face heading 60 px, bullets 40 px, ticks 48 px, chips 38 px, captions 40 px; section titles 66 px.
- At most five rows on a panel, three bullets under a heading, four ticks, three chips. Figures always with their currency sign and thousands separator.

## Motion and pacing

- **Measured on the full 13 min 22 s source:** 47 hard cuts between the two worlds (about one every 17 seconds), plus punch-in jump cuts inside the long face stretches. Face stretches last about 12 seconds (median; 3 to 50 s); board stretches about 8 seconds (median; 3 to 30 s, and one 111 second stretch where the comparison table fills in a column at a time while the presenter talks it through in the card).
- **Pace:** about 155 to 170 words a minute (estimated from the source's syllable rate, not a transcript), calm and steady, with tight edits: pauses and breaths are cut out (the source is silent about 10% of the time, in short gaps). For a 12 minute video, write about 1,900 to 2,000 words.
- **Boards build in the order of the voice.** The title arrives first (fade and a 14 px rise, 0.35 s). A line drawing draws on in about 0.9 s, then each coloured block grows left to right in about 0.55 s on the word that names it. Diagram icons pop in one at a time (0.9 s apart) with their arrows drawing between them. Panel pills slide down 22 px and fade in, 0.45 s apart; the locked row unlocks on its word. Table cells fill one column at a time, row by row within it, about 0.8 to 0.9 s per column, then the highlight turns orange. Chart lines draw left to right over about 2 seconds.
- **Over the face,** headings fade in, bullets write on left to right (a 0.4 s wipe), ticks pop (scale 0.9 to 1 with a tiny overshoot) then their words slide in 20 px, chips pop one by one 0.5 s apart, bars grow from the left in 0.6 s, stacks grow from the base up. Everything over the face clears with a 0.3 s fade, or with the cut.
- **The face card never moves,** and the board never zooms or pans: only its content changes.
- **Section cards** hold about 2 to 3 seconds: the glow fades up (0.5 s), the title fades in, the brush stroke draws on (0.6 s).
- **Shots change on a word,** never in the middle of one. No transitions except the section-card fade.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 4.5 s | Presenter talks; an orange-outlined video card pops up top right |
| 4.5 to 7.5 s | A channel page full screen, one video outlined in orange |
| 7.5 to 20 s | Presenter; a heading and bullets write on top left, a second heading top right |
| 20 to 25 s | Board: a line-drawn car fills with green and yellow, face card on the right |
| 25 to 30 s | Presenter, then a peach panel of dark pill rows with a padlock |
| 30 to 35 s | A car photo and a big price over a comparison table filling in, face card on the right |
| 35 to 39 s | Presenter with a cut-out object and two labels on the right |
| 39 to 44 s | Presenter talking |

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. Direct it as warm, calm and expert, like advice from a friend who knows the subject; give numbers slowly and clearly. Get word-level timings with it. Cut breaths and pauses longer than about 0.4 s.
- **Music:** barely there. The source has a light bed so far down it drops out in places; the voice carries the video. Use `sounds/music.ogg` (a light acoustic track), about 26 LU under the voice, ducked a little more while the voice talks; let it come up slightly (to about 18 LU under) on section cards.
- **Sound effects:** small, soft and sparse, only when a graphic lands, never on every word. About one every 5 to 6 seconds on average across the source, more on busy boards, none on plain talking stretches. Use the set in `sounds/`:

  | Sound | Use it for | Level | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|-------|--------|
  | `pop.ogg` | A pop-up card, a chip, a cut-out object or a stack's top block appearing | about 20 dB under the voice | "soft round pop, short, friendly" |
  | `item.ogg` | A pill row, bullet, tick, tile or segment arriving; a padlock unlocking | about 22 dB under | "soft UI select click, very short" |
  | `turn.ogg` | The cut to a board or a section card | about 20 dB under | "soft page-turn tick, short" |
  | `fill.ogg` | A drawing filling with colour, a table column filling in, a bar or line growing | about 24 dB under | "soft paper scroll, under a second" |

  Put each effect's loudest point exactly on the frame where the thing lands. Never two effects within 0.35 s of each other (the mixer drops the second).
- **Mix:** voice normalised to about -16 LUFS. Effects at the levels above, music about 26 LU under the voice. Then the full mix to -14 LUFS with a true peak of -1.5 dB. `kit/mix.py` does all of this from the cues `kit/render.py` writes. (The source itself sits at about -17.6 LUFS.)

The sound sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph, at about 160 words a minute for the length I asked for.
2. Open on the face in the first second with a sharp, practical question and why getting it wrong costs money or time; tease the options as number tiles with a padlock on the one you will reveal last.
3. Lay out the options on a peach panel, one locked row. Then one section per option: a face stretch with a heading and bullets over it, then a board that explains it (a line drawing that fills as you name its parts, or an arrow diagram).
4. A section card, then the side-by-side comparison: the price, then a table with real figures filling in column by column while you talk it through. Then the twist or the alternative (a split bar or a chart), and the verdict over the face (ticks, a caption with an arrow).
5. Close with a questions panel (the three or four questions to ask before deciding) and a short face stretch.
6. Mark every line as FACE (and which over-the-face block, if any), BOARD (which block) or SECTION, following the face plan I picked. Mark every figure with its source.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. Turn the approved script into a shot list in the kit's format (`kit/demo.json` shows every block): each shot's type, length, words and numbers, the face card (`rect`, `circle` or `none` per the face plan) and the time each part lands. Estimate times at about 160 words a minute; they are set from the real voice in stage 6.
2. Run `python3 kit/render.py shots.json out/ --stills` for one still per shot, and lay them out as a numbered sheet with the line, the move and the face (full, card, none) under each.
3. Compare every still with `reference/frames/`: light grey board with a faint grid, black outlines, flat fills, orange as the only loud colour, the face card on the right; over-the-face words bold white with a shadow, no boxes.
4. Add the cost: face minutes for the plan I picked and the HeyGen price, the voice characters, and any OpenArt images (a room plate or cut-outs, about 10 to 45 credits each).

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill in one take and get word timings. Set each shot's start, and each part's `at` time, to the word it belongs to.
2. Cut the voice at the face spans, render those pieces with HeyGen (Avatar 6, 1080p, my twin), and build the face track with `python3 kit/facetrack.py spans.json voice.wav face.mp4`. Add the punch-ins on long face stretches.
3. Render with `python3 kit/render.py shots.json out/ --face face.mp4`, then check frames (see "Checks") before going on.
4. Mix with `python3 kit/mix.py out/ --voice voice.wav`. It writes `out/final.mp4`.
5. Check every number on screen against its source, and hand me one MP4 at the size I chose, 30 fps, H.264, AAC. Tell me what it cost.

## Do's and don'ts

- Do keep the two worlds apart: a dim warm room for the face, a flat light grey board for the graphics, and hard cuts between them.
- Do build every board in the order the voice names things; colour arrives only when its part is said.
- Do keep the face card in the same place on every board of a video (or leave it out, per the face plan), and use the circle only on arrow diagrams.
- Do keep words over the face bold, white and few, with a soft shadow and no box behind them, in the clear left or bottom of the frame.
- Do use orange for the one thing that matters on each screen: the winning figure, the end object, the last step, the tick.
- Do break long face stretches with a punch-in on a word boundary.
- Don't put more than five rows on a panel, three bullets under a heading or three chips on screen.
- Don't zoom, pan or tilt a board; don't add glows, gradients on boards or 3D.
- Don't show a figure without a source in the script, or copy the inspiration's set, face, channel or wording.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video (one from the start, one from the middle and one from the end) look like the same series as `reference/frames/`, without any of the source's people, set, words or brand.
- The face share matches the plan I picked, every face spot starts and ends on a settled frame, and the face card sits in the same place on every board that has one.
- Every board element lands on the word that names it (within 0.2 s), and every sound effect lands on its frame.
- Every figure on screen matches its source and the script, with its currency sign and separators.
- Every on-screen word is spelled right; table cells and labels are readable at 720p and on a phone at the video's size; no text is cut off.
- The voice is clear over the music and effects for the whole video; the music never pokes out between sentences.
- The mix is about -14 LUFS with a true peak no higher than -1.5 dB.
- The final file plays from start to end with sound.
