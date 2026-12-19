# Sage Flowchart video style

A calm, considered technical explainer led by a person talking to camera. A presenter sits in a warm, sunlit room with wooden shelves and lamps and carries most of the video; between their lines the explanation moves onto quiet off-white pages where a flowchart builds itself in sage green (warm grey boxes, sage diamonds, thick dark arrows with rounded elbows), onto a pale sage stage with faint doodled wavy lines where off-white terminal and code cards slide up and overlap, and onto a titled bar chart on a white card. Back on the presenter, small white pills stack in the lower right and terracotta bars count up beside them. A serif line titles each section. Terracotta is used for one thing at a time: the risky branch, the winning bar, the line that matters. It suits explaining how a system, product feature or process works, step by step, in 3 to 10 minutes.

> **Credit.** This style is inspired by [How auto mode works with Claude Code](https://www.youtube.com/watch?v=b8SV4U6fEIc) by Claude. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



**This is a face-led style.** The presenter is on screen for a large share of a long video, so the face is the main cost and the main decision (see "Presenter (face) plan").

## At a glance

| | |
|---|---|
| **Good for** | Explaining how a product feature, system or process works, developer and technical explainers, feature launches with a clear model, thought leadership with one model to draw, 3 to 10 minutes. |
| **Not good for** | Hype promos, emotional brand films, social shorts, long click-by-click screen tutorials, videos with no logic to draw. |
| **Best audience** | Developers, technical buyers, operators and thoughtful professionals with a calm, editorial, design-led taste. |
| **Pros** | Feels expert and trustworthy. Every graphic is simple and built in code (a working kit is included). Diagrams make complex logic easy to follow. The presenter carries the pace, so fewer graphics are needed per minute than in a graphics-only style. |
| **Cons** | Needs a clear logical model to draw. Quiet by design, so it lives or dies on the script. The face is the expensive part: a face-heavy 6 minute video means minutes of HeyGen rendering. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/sage-flowchart
```

Then open and look at every image in `styles/sage-flowchart/reference/` and pull a few frames from `styles/sage-flowchart/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Flowcharts, title pages, code and terminal cards, chart pages, pills, bars and every word | **Code**: `kit/sage.py` (Python, Pillow and NumPy), one frame at a time at 30 fps. HTML and SVG in headless Chrome (Playwright) is an equal choice if you prefer it | Required, free |
| The sage wavy-line stage | **Code**: `wavy_bg()` in `kit/sage.py` | Required, free |
| Real code, settings or terminal content | My own snippets, settings or terminal output, redrawn as clean cards | Made-up, unbranded commands and settings drawn in code |
| Presenter face | **HeyGen** (Avatar 6 or newer, 1080p): my own digital twin, rendered only for the face spots in the face plan I picked | Film yourself in a warm room and use that, or leave the face out (see "No face" under "Presenter (face) plan"). Without a face the video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: click, node, draw, bar. Included, free to use (CC0) | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`, a calm loop. Included, free to use (CC0) | Already included, or leave it out (the source of this style has none) |
| Voice | **ElevenLabs**, library voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. HeyGen renders the face from this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Get word timings with Whisper |
| Mixing and assembly | `kit/mix.py` and ffmpeg. Fonts: Source Serif 4, Inter and JetBrains Mono (free, Google Fonts; put the files in `kit/fonts/`) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), product demo, thought leadership, promo (feature launch).

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | None | Real snippets, settings or figures to show (with sources); logo |
| Product demo | The real commands, settings or screens for every step shown (as text, or screenshots 1600 px wide or more), one per card beat | A short terminal recording to copy commands from |
| Thought leadership | None | Figures, with sources |
| Promo (feature launch) | The feature's real name, its one-line promise, every figure shown (with sources) and the real settings or commands | Logo |

**General vibe (no screenshots):** Explainer and thought leadership need no screenshots: code, settings and terminal cards hold made-up, unbranded commands written to fit the script. A product demo or promo needs my real commands, settings or screens, redrawn as clean cards (never pasted as screenshots).

**Presenter:** a face-led style. Face share is my choice (see "Presenter (face) plan"): light about 15%, medium about 30%, heavy about 45% (like the source), or the whole video. HeyGen is the most expensive part, so give me each choice's rough cost before I pick.

**Does not make:** social short (the diagrams need room and time, and a 30 second short has no room for a face plan) and testimonial (no customer voice in this look). Suggest a style from `styles/index.md` that does.

## Presenter (face) plan

The source this style comes from is a 5 min 42 s video in which the presenter is on screen about 43% of the time: 12 face spots of 3 to 20 seconds through the middle, and one long closing stretch of about 50 seconds with pills and bars stacking beside them. A face-led video is longer and shows the face far more than a graphics style, so plan the face first, because it sets both the cost and the edit.

**Ask me in stage 1 how much face I want**, offering this style's plans below in place of the general percentages in "Start here", with the rough cost of each choice for my video's length. Check HeyGen's current price per minute of Avatar video at 1080p before you quote; the face minutes are the face share times the length.

| Face plan | Share | Where the face goes | Good when |
|---|---|---|---|
| Light | about 15% | The hook (5 to 10 s, with a bar beside me), one short spot at each section change (3 to 5 s), and the close (10 to 15 s) | The budget is tight or the graphics carry the story |
| Medium (recommended) | about 30% | Hook, a 6 to 12 s spot between every section, a pills recap mid-way, and a 20 to 30 s close with pills and bars | Most explainers |
| Heavy (like the source) | about 45% | Everything in medium, plus face spots that carry whole points with pills or a bar beside me, and a long close | Thought leadership where the person is the brand |
| Full | 100% | The whole video is the face; graphics only as pills and bars beside me | Short talks; costly for long videos |
| No face | 0% | Run the graphic beats full screen and replace each face spot with a title page or a pills page on off-white | No HeyGen and no camera |

Rules for the face, whatever the plan:

- **Render only the face spots.** Cut the voice-over into the face spans from the storyboard and send HeyGen only those (plus 0.3 s of handle each side). The voice runs on under the graphic beats without a face, so a medium plan costs about a third of a full-face video.
- **One look for the whole video:** my own digital twin, chest up, centred, eyes to camera, a plain solid top, in a warm room: wooden shelves, a plant, a lamp or two, soft afternoon light from one side, the background soft. If my HeyGen look has a different background, use a look with a warm room, or give HeyGen a photo of a warm room that I own as the background; never another creator's set.
- **Keep the right third clear** of anything that matters in the face shot: pills, bars and labels live there (lower right for pills, right third for bars).
- **Each face spot is at least 3 seconds** and starts and ends on a settled frame (no mid-blink, no mid-gesture). Cut in and out of the face with the 0.4 s crossfade, never a hard cut, so the change of world (warm room to flat page) feels soft.
- **Pick reference frames from the whole video, not the start**, when you judge your stills: `reference/frames/` holds face frames from the hook, a mid-video spot and the close.

## Reference images

This style was added from a well-known company's product explainer (a face-led feature explainer). Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move). The kit in `kit/` is our own code and draws every graphic beat.

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice: the presenter with a terracotta bar rising beside them, terminal cards stacking on the sage wavy-line stage, the serif section title, a flowchart building, a settings card on sage, white pills stacking beside the presenter, and a two-bar chart | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Thirteen frames from across the whole 5 min 42 s source, named by what they show: `01` hook (face with a bar), `02` presenter framing, `03` terminal cards on sage, `04` terminal close-up, `05` section title writing on, `06` first flowchart node, `07` two-column comparison, `08` decision flowchart, `09` chart page, `10` wide flowchart with a terracotta branch, `11` settings card on sage, `12` face with four pills, `13` face with two bars | The target for type size, colours, where words sit, how little text there is, and how the face is framed at the start, middle and end |
| `kit/` | Working code for every graphic beat, a 14 second demo and the mixer | Build with it (see `kit/README.md`) |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their product names, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

**Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080; the source is 16:9.
- **16:9:** face centred; flowcharts centred with lots of empty page around them; cards placed off-centre and overlapping.
- **9:16:** face in the top 55% (chest up), pills and bars in the bottom 45% under the face, not beside it; flowcharts run top to bottom and fill the width with 80 px margins; code cards fill the width, 2 or 3 at most; chart pages stack the title above a taller card.
- **4:5:** face centred, pills lower right as in 16:9 but 80% size; flowcharts centred; cards full width.

**Three worlds and one rule: one beat, one world.** Every shot is exactly one of these, never a mix.

1. **The warm room (presenter).** A real-looking, sunlit room: wooden shelves with a plant, a vase, books and a small table lamp, a tripod floor lamp, soft afternoon light from the left, the background softly out of focus. The presenter sits centred, chest up, eyes to camera, in a plain solid top (a deep warm red in the source). Warm browns, honey and cream; nothing cold. Overlays sit on the face shot, never a box around it.
2. **The off-white page.** Flat `#F3F2ED`, nothing else: no texture, no grid, no logo. Used for section titles and every flowchart and comparison table.
3. **The sage stage.** Flat pale sage `#BDD2C9` covered with faint, thin, lighter wavy lines `#CFE0D8` that wander and loop like a topographic doodle (about 12 to 16 lines across the frame, 3 to 4 px). Used only for code, settings and terminal cards.

A fourth page type appears for data: **the chart page**, warm grey `#E7E4DB` with a big white-ish card `#F8F7F3` holding a bar chart.

**Flowcharts** (`reference/frames/06`, `08`, `10`):
- Boxes: warm grey `#E6E4DC`, rounded about 10 px, no border, no shadow, one short label in dark ink `#2B2A27`; a box may carry a second, smaller grey line (`Tier 1` / `read-only`).
- Decisions: a sage diamond `#C5D3BF` (a square turned 45 degrees, about 340 px wide in a simple chart), label centred.
- Arrows: dark ink, thick (about 4.5 px at 1080p), right-angled with **rounded elbows** (about 22 px radius), a solid triangular head; a split from one node fans into two with a rounded branch. Tiny grey labels (`Tool call`) sit beside an arrow.
- Size by node count: a 3 to 5 node chart has labels about 42 px and fills the page height; a 8 to 12 node chart (the tiers chart) drops to about 24 px labels and sits wider. Charts read top to bottom with no crossing arrows.
- The hot path: when the script names the risky or chosen branch, that box turns terracotta `#D97757` with white text and its arrow turns terracotta. One hot thing per frame.
- Comparisons (`07`): two columns with small grey headers ("Full conversation" / "What the checker sees"), rows as pale grey bars, an arrow between matching rows; rows that are left out fade to ghost grey.

**Cards on the sage stage** (`03`, `04`, `11`):
- Off-white `#F9F8F4`, rounded about 10 px, a soft drop shadow, a thin header line with a small grey file name (`settings.json`) or a coloured tool name for a terminal card.
- Code cards have a line-number gutter and soft token colours: keys terracotta, strings sage green `#5E8C6A`, comments grey; collapsed sections show as a small `•••` chip.
- Terminal cards are smaller, plain mono text with a question and numbered answers (`> 1. Yes`).
- Cards come in two scales: a group of two or three small cards overlapping in the middle of the stage, or one card so large it bleeds off the right and bottom edges (a close-up). A line that matters gets a pale green band.

**Over the presenter** (`01`, `12`, `13`):
- **Pills:** white rounded pills (about 420x88 px, fully rounded ends), one serif label each, stacking upward from the lower right, the newest at the bottom pushing the others up; up to four.
- **Bars:** one or two bars standing in the right third: terracotta for the main figure, pale terracotta `#EDC3B4` for the comparison; a big white percentage above each, a tiny white label under it, a white title above the pair and a tiny source note under it.

**Section titles** (`05`): one serif line centred on the off-white page, about 56 px, dark ink, each word fading in from a pale ghost grey. Two in the source video: one per part.

**Colours.** Off-white `#F3F2ED`, card off-white `#F9F8F4`, warm grey `#E6E4DC` and `#E7E4DB`, ink `#2B2A27`, soft ink `#726F66`, sage `#BDD2C9` and `#C5D3BF`, sage line `#CFE0D8`, code green `#5E8C6A`, terracotta `#D97757` and pale `#EDC3B4`. Nothing saturated except terracotta, and never two terracotta things at once.

### On-screen type (set in code)

- **Fonts:** Source Serif 4 for section titles and pill labels; Inter (Regular, SemiBold) for flowchart labels, chart titles and bar figures; JetBrains Mono for code and terminal cards. All free on Google Fonts.
- **Sizes (1920x1080):** section title about 56 px; flowchart labels about 42 px (simple) or 24 px (wide); arrow labels 26 px (simple) or 16 px (wide); chart title about 40 px SemiBold with a 20 px grey subtitle; code about 22 px with 34 px lines; terminal text about 18 px; pill labels about 34 px serif; bar figures about 54 px SemiBold white.
- **How much text:** one title line per page; flowchart labels of one to three words; no sentences on screen except inside code comments and terminal prompts. Never subtitles.

## Motion and pacing

**Pace of the whole video.** The source runs 5 min 42 s with about 24 beats, an average of about 14 seconds a beat. Face spots run 3 to 20 seconds, except a long closing stretch of about 50 seconds that is kept alive by pills and bars arriving beside the presenter. Graphic runs last 2 to 46 seconds; a long run is broken into steps by hard cuts or by the next piece of the chart building, never by a camera move. The presenter speaks at about 139 words a minute over the whole video (about 150 while actually talking), with a pause of about 0.7 s every 7 seconds or so (measured with Whisper on the full source, not the reel). Keep Bill at his normal speed and write the script to the length: about 140 words per finished minute.

**How things move (all built with `kit/sage.py`):**
- **Flowchart nodes** fade in and rise 8 px over 0.35 s with an ease-out, one at a time, each on the word that names it. **Arrows** draw from tail to head over 0.35 s, then the head appears; the arrow's label fades in after it. Build top to bottom. When the chart grows past the page, cut to a wider version of it (smaller labels) rather than zooming.
- **Hot path:** a box and its arrow switch to terracotta in one frame on the word "risky", "blocked", "this one" (whatever the script stresses).
- **Section titles** write on word by word, a word every 0.22 s, each fading from ghost grey to ink over 0.45 s; hold 1 to 1.5 s after the last word.
- **Cards** slide up 40 px and fade in over 0.45 s with an ease-out, about 0.7 s apart, each overlapping the last; code lines reveal one by one (0.12 s apart). Close-up cards cut in hard and then reveal their lines; a later change to the same file is a hard cut to the same card with the new lines.
- **Bars** grow from zero with an ease-out over 0.8 to 0.9 s while their figure counts up; a second bar starts 0.25 to 0.3 s after the first.
- **Pills** pop in over 0.3 s (fade plus a 10 px rise), 0.35 s apart, each on the word it names.
- **Between worlds:** a soft 0.4 s crossfade between the presenter and any page. **Inside a world:** hard cuts (title page to flowchart, one card close-up to the next).
- **No camera moves** on pages: no zooms, pans or push-ins. The only motion is things arriving. The face shot is static too.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 4 s | Presenter; a small terracotta bar grows into a tall one beside them, counting up |
| 4 to 10.5 s | Presenter talking |
| 10.5 to 17 s | Sage wavy-line stage: three terminal cards stack in one after another |
| 17 to 20 s | A crossfade back to the presenter |
| 20 to 24 s | The serif section title on off-white, then the first flowchart node |
| 24 to 29 s | The flowchart builds (agent, tool call, a decision, approve or deny), then a two-column comparison |
| 29 to 34 s | A settings file card on sage, a second card sliding over it |
| 34 to 39 s | Presenter with white pills stacking in the lower right |
| 39 to 44 s | Presenter with a two-bar chart in terracotta |

**Where things sit in the full source** (to plan your own beat sheet): 0 to 10 s face with the hook bar; 10 to 17 s terminal cards on sage; 17 to 26 s face; 26 to 38 s section title and first flowchart; 38 to 66 s face and comparison pages; 66 to 112 s a 46 s run of flowcharts and comparisons; 112 to 170 s face spots between a chart page and the tiers flowchart; 170 to 202 s the tiers flowchart with its hot branch; 202 to 216 s face and the second section title; 221 to 266 s a 45 s run of settings cards on sage; 266 to 289 s face and cards; 289 s to the end, face with pills, then bars.

## Sound

**What the source does:** voice only. There is no music bed and there are no sound effects; between sentences the audio drops to silence (about -80 dB), and the voice sits at about -27 LUFS. The quiet is part of the feel. So this style's own sounds are optional and very small.

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, never slowed. Tell me which voice you are using when you show the script, and use another if I name it. Direct it as a calm engineer who teaches well, talking to one person. One take for the whole script so the pacing flows; get word timings.
- **Music (optional, on by default):** `sounds/music.ogg`, a gentle calming loop. About 26 LU under the voice, ducking a further 4 dB while the voice speaks, fading in over 1.5 s at the start and out at the end. If I ask for the "pure" version, leave it out, as the source does.
- **Sound effects (optional, on by default):** small and sparse; a presenter style lives on the voice. Effects only mark a graphic arriving, never every word, and never on the face spots except for pills and bars.

| File | Use it for | Level | Where it lands | Prompt for a custom ElevenLabs version |
|---|---|---|---|---|
| `click.ogg` | A pill landing beside the presenter | about 24 dB under the voice's peak | The pill's first fully visible frame | "soft wooden click, close, dry" |
| `node.ogg` | A flowchart node or a card appearing | about 24 dB under | The frame the node finishes rising, or the card settles | "very soft short pop" |
| `draw.ogg` | An arrow or a block of code drawing on | about 26 dB under | The start of the draw | "soft paper slide, short" |
| `bar.ogg` | A bar growing, a figure counting up | about 22 dB under | The start of the growth | "gentle rising tone, 0.3 s" |

At most one effect per half second and about three to six per 10 seconds in a building chart; none during plain face talking. `kit/mix.py` lands each effect's loudest point on its cue time.

- **Mix:** voice normalised to about -16 LUFS; music and effects at the levels above; then the full mix to -14 LUFS with a true peak of -1.5 dB (`kit/mix.py` does this).

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph, about 140 to 150 words a minute of finished video. Mark every paragraph FACE (the presenter on camera, with any pills or bar beside them) or a graphic beat (TITLE, FLOW, COMPARE, CARDS, CHART), following the face plan I picked in stage 1.
2. Open on the face with one surprising number shown as a bar beside the presenter, then the question the video answers, then one real example on the sage stage (a card or two).
3. Split the body into two or three parts, each opened by a serif section title. In each part, draw the model once as a flowchart, then zoom in on each part with a card or a comparison. Put a short face spot between parts.
4. End on the face: restate the model in one sentence while its parts stack as pills, then the one figure that proves it as bars.
5. Every figure has a source I gave or one you found and named; every command or setting is mine (product demo, promo) or clearly made up (general vibe).

Then stop and wait for my yes.

### Stage 4: the storyboard

1. **Beat sheet:** every beat with its line, its world (FACE, TITLE, FLOW, COMPARE, CARDS, CHART), its length, what builds on which word, and which sound lands where. Add up the face seconds and check they match the face plan.
2. **Cost:** HeyGen face minutes times the current price, plus the voice. Tell me the total.
3. **Stills:** draw one still per beat at full size with `kit/sage.py` and the real words: `title_page`, `flowchart` (with `Node` and `Edge`), `card_layer` plus `card_stage`, `chart_page`, and for face beats `pills` or `side_bars` over `placeholder_room()` (or a frame of my HeyGen look if I have one).
4. **Compare** each still with `reference/frames/` and `examples/keyframes/`: flat off-white pages, sage diamonds, rounded arrow elbows, terracotta only once per frame, cards overlapping with soft shadows, the right third of face shots holding the overlays.
5. **Sheet:** lay the stills out as a numbered sheet with the line, the world, the length and the face plan's cost. Show it and wait for my yes.

### Stage 6: the final video

1. **Voice:** generate the voice-over with Bill in one take and get word timings (or Whisper on my own recording).
2. **Face:** cut the audio into the face spans (plus 0.3 s handles) and render each with HeyGen at 1080p from that audio, with my twin's warm-room look. Check each clip starts and ends on a settled frame.
3. **Graphics:** write a render script modelled on `kit/demo.py`: a beat list with start and end times taken from the word timings, each node, arrow, card line, pill and bar timed to the word that names it. Render at 30 fps (split the frame range across processes).
4. **Edit:** 0.4 s crossfades between the face and pages, hard cuts inside a world. Use `crossfade()` from the kit or ffmpeg's `xfade`.
5. **Sound:** write a cue list (`["node", 12.4]`...) from the same times and run `kit/mix.py cues.json mix.wav voice.wav`.
6. **Encode:** one MP4 at my size, 30 fps, H.264 (CRF 18), AAC 192 kbps. Run the checks below, then hand it over with what it cost and anything that differs from the storyboard.

## Do's and don'ts

- Do keep one beat in one world: the warm room, the off-white page, the sage stage or the chart page.
- Do build every diagram one piece at a time, on the word that names it, top to bottom.
- Do keep terracotta for the single thing that matters most in a frame.
- Do keep the face shots clean: overlays only in the right third, pills lower right, bars standing beside the presenter.
- Do crossfade between the face and pages, and hard cut inside a world.
- Do redraw every real command, setting or screen as a clean card; never paste a screenshot.
- Do let silence breathe: pauses between sentences stay quiet.
- Don't zoom, pan or push in on a page; the only motion is things arriving.
- Don't add gradients, glows, outlines, textures on pages, or shadows heavier than a soft drop under cards.
- Don't put sentences or subtitles on screen.
- Don't copy the inspiration's set, face, product names, figures or wording.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video (one face, one flowchart, one card stage) look like the same series as `reference/frames/`, without any other company's brand, product names or words.
- The face share matches the plan I picked (add up the face seconds), and every face spot starts and ends on a settled frame.
- Every flowchart reads top to bottom with no crossing arrows, and each node lands on its word (within 3 frames).
- Only one terracotta thing in any frame.
- Every figure on screen has a source and matches the script; every command or setting is mine or clearly made up.
- Every on-screen word is spelled right.
- Code cards and the smallest flowchart labels are readable on a phone at the video's size.
- The voice is clear over the music and effects for the whole video; the mix is about -14 LUFS with a true peak at or under -1.5 dB.
- The final file plays from start to end with sound.
