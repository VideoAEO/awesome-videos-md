# Sage Flowchart video style

A soft, considered technical explainer. A presenter talks to camera in a warm, sunlit room with wooden shelves and lamps; the explanation moves onto off-white pages where a flowchart builds itself in calm sage green (boxes, diamonds, arrows), onto a sage background with faint wavy lines where off-white terminal and code cards stack up, and back to the presenter with small labels and a terracotta bar chart beside them. A serif title marks each section. It suits explaining how a system or feature works, step by step, with a light touch.

## At a glance

| | |
|---|---|
| **Good for** | Explainers of how a product feature or system works, developer and technical explainers, feature launches, thought leadership with a clear model, 3 to 10 minutes. |
| **Not good for** | Hype promos, emotional brand films, long screen tutorials with many clicks. |
| **Best audience** | Developers, technical buyers and thoughtful professionals. Calm, editorial, design-led taste. |
| **Pros** | Feels expert and trustworthy. Every graphic is simple and built in code. Diagrams make complex logic easy to follow. |
| **Cons** | Needs a clear logical model to draw. Quiet by design, so it needs a strong script. The warm set behind the face matters. |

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
| Flowcharts, code cards, bar charts, labels and every word | **Code: HTML, CSS and SVG in headless Chrome** (Playwright) | Required, free |
| The sage wavy-line background | **Code**: an SVG of soft, hand-drawn-looking wavy lines on sage | Required, free |
| Real code or terminal content | My own snippets or a recording of my terminal, redrawn as clean cards | Generic, made-up commands and settings drawn in code |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: click, node, draw, bar. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Source Serif 4, Inter and JetBrains Mono (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer (including tutorials), product demo, thought leadership, promo (feature launch).

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Explainer | None | Real snippets or settings to show; logo |
| Product demo | The real commands, settings or screens for every step shown (text or screenshots, 1600 px wide+) | A short terminal recording |
| Thought leadership | None | Figures, with sources |
| Promo (feature launch) | The feature's real name, its one-line promise, the figures shown (with sources) and the real settings or commands | Logo |

**General vibe (no screenshots):** Explainer and thought leadership need no screenshots: code and terminal cards hold made-up, unbranded commands. A product demo or promo needs my real commands, settings or screens, redrawn as clean cards.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). The presenter talks to camera from a warm, sunlit room for the hook, between sections and at the end, with labels, pills and a bar chart placed beside them. About 30 percent face suits it. This style is partly screen-based but uses redrawn cards, not raw recordings, so screenshots are optional.

**Does not make:** Social short (the diagrams need room and time) and testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a well-known company's product explainer. Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the presenter with a terracotta bar rising beside her, terminal permission cards stacking on a sage background with wavy lines, the serif section title, a flowchart building (agent, classifier, approve or deny), a settings file card on sage, white pills stacking beside the presenter, and a two-bar chart | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, diagrams run top to bottom and code cards fill the width; the presenter sits in the bottom 40 percent. For 4:5, crop to the middle.
- **Presenter shots.** A warm, sunlit room: a wooden shelf with a lamp, a plant and a few objects, a tripod lamp, soft afternoon light. The person sits centred, chest up, in a plain solid top, speaking straight to camera.
- **Pages.** Off-white `#F3F2ED` with nothing else, for titles and flowcharts.
- **Section title.** One serif line, centred, dark `#2B2A27`, about 56 px ("How it works"), writing on word by word.
- **Flowcharts.** Small rounded boxes in light warm grey `#E6E4DC` with dark labels, sage diamonds `#C5D3BF` for decisions, thin dark arrows with tiny labels. One node or arrow builds at a time, top to bottom. A risky branch turns terracotta `#D97757`.
- **Sage stage.** Pale sage `#BDD2C9` covered with faint, thin, lighter wavy lines `#CFE0D8`, like a topographic doodle. Off-white cards `#F9F8F4` with a thin header line, mono text and small coloured code tokens stack and overlap on it.
- **Beside the presenter.** White rounded pills with small serif labels stacking in the lower right, and a bar chart in terracotta `#D97757` (and a pale terracotta `#EDC3B4` for the comparison) with a small white label and big white percentage.
- **Colours.** Off-white, sage, warm greys and terracotta only.

### On-screen type (set in code)

- **Fonts:** Source Serif 4 for titles and pill labels; Inter for diagram labels; JetBrains Mono for code and terminal cards.
- **Sizes (1920x1080):** section titles about 56 px; diagram labels about 22 px; code about 22 px; percentages about 40 px white; pill labels about 22 px.
- Code cards use a soft palette: keys in terracotta, strings in sage-green `#5E8C6A`, comments grey.

## Motion and pacing

- **Calm and clean.** A hard cut about every 15 seconds; inside graphic beats things build gently: nodes fade and rise 8 px into place, arrows draw, cards slide up and settle, slightly overlapping, with soft shadows.
- **Code cards** reveal line by line; a highlighted line can get a pale band.
- **Bars** grow from zero with an ease-out as the number counts up.
- **Transitions.** Soft crossfades (about 0.4 s) between the presenter and graphic pages, hard cuts inside a section.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 4 s | Presenter; a small terracotta bar grows into a tall one beside her, counting to 97% |
| 4 to 10.5 s | Presenter talking |
| 10.5 to 17 s | Sage wavy-line stage: three terminal cards stack in one after another |
| 17 to 20 s | A crossfade back to the presenter |
| 20 to 24 s | The serif section title on off-white, then the first flowchart node |
| 24 to 29 s | The flowchart builds: agent, tool call, classifier, approve or deny; then a two-column comparison |
| 29 to 34 s | A settings file card on sage, a second card sliding over it |
| 34 to 39 s | Presenter with white pills stacking in the lower right |
| 39 to 44 s | Presenter with a two-bar chart in terracotta |

The full inspiration video is under 6 minutes with a hard cut about every 15 seconds, and the presenter speaks at about 170 words a minute (measured from its transcript).

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Clear, calm and precise, like an engineer who teaches well. About 165 words a minute.
- **Music:** `sounds/music.ogg`. A gentle, calming loop ("A Small Fire Will Do"), very low, about 26 LU under the voice, mostly felt under graphic pages.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `click.ogg` | A pill or label landing beside the presenter | about 24 dB under the voice | "soft wooden click" |
| `node.ogg` | A flowchart node or card appearing | about 24 dB under | "very soft pop" |
| `draw.ogg` | An arrow or a code block drawing on | about 26 dB under | "soft paper slide" |
| `bar.ogg` | A bar growing, a figure counting up | about 22 dB under | "gentle rising tone, 0.3 s" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open with one surprising number, shown as a bar beside the presenter, then the question the video answers.
3. Explain the system as a sequence: draw it once as a flowchart, then zoom in on each part with a code or settings card. End by restating the model in one sentence while the parts stack as pills beside the presenter.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. List every shot: line, type (FACE, FACE with bar or pills, title page, flowchart, sage card stage), length.
2. Draw every flowchart, card stage and chart at full size in HTML and SVG with the real words.
3. Compare with `examples/keyframes/` and `reference/frames/`: off-white pages, sage diamonds, terracotta only for emphasis, thin lines.
4. Lay them out as a numbered sheet with the HeyGen cost for the face share.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face spots with HeyGen from the same audio.
3. Render every graphic beat in headless Chrome at 30 fps, each node, arrow, card and bar timed to the word that names it.
4. Edit with crossfades into graphic pages, add the sounds and the music, and encode.
5. Check every figure and every command on screen.

## Do's and don'ts

- Do build diagrams one piece at a time on the word.
- Do keep terracotta for the one thing that matters most in a shot.
- Don't add gradients, glows or shadows heavier than a soft drop.
- Don't copy the inspiration's set, face, product names or wording.

## Checks

- Every diagram reads top to bottom with no crossing arrows.
- Every figure has a source.
- Code cards are legible at 720p.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
