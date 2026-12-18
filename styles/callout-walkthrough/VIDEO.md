# Callout Walkthrough video style

A clear, friendly software tutorial. A presenter talks from a warm home office, the screen recording takes over for each step, and the edit tells you exactly where to look: a yellow-orange outlined box with a dot and a line pointing to a white caption, white pill labels in the corner naming the example ("Example 2 | Processing PDFs"), and dark title cards in small mono capitals between chapters. It suits a long tutorial or product walkthrough that has to stay easy to follow.

## At a glance

| | |
|---|---|
| **Good for** | Tutorials, product demos and how-to walkthroughs of software, 5 to 25 minutes, with chapters. Course-style explainers. |
| **Not good for** | Short punchy promos, brand films, thought leadership with no screen to show, anything that needs dramatic visuals. |
| **Best audience** | People learning a tool: knowledge workers, marketers, operators and small-business owners on YouTube. |
| **Pros** | Very easy to follow: the viewer always knows where to look. Cheap to make once you have recordings. Chapter cards make long videos feel organised. |
| **Cons** | Lives or dies on clean, real screen recordings. Many callouts to time by hand. The face card covers a corner of the screen. |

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
| Callouts, pills, title cards and every word | **Code: HTML and CSS in headless Chrome** (Playwright), rendered as transparent overlays over the screen recordings | Required, free |
| Screen recordings | **My own screen recordings** of each step (1920x1080 or larger), with the cursor visible | Required for promo and product demo. For an explainer in the general vibe, generic screens built in code |
| Zooms and assembly | **ffmpeg** (or Python with Pillow) for the slow zooms into the recording and the face card | Required, free |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: click, highlight, pill, card, tick. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Inter and JetBrains Mono (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** product demo, explainer (including tutorials), promo.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Product demo | A screen recording of every step shown, in order, 1920x1080 or larger, cursor visible | Logo; the product's accent colour |
| Explainer | Screen recordings of the steps if I want to show my own product; otherwise none | Logo |
| Promo | Two to four screen recordings of the key features (1920x1080+), and a logo | A call to action and URL for the end |

**General vibe (no screenshots):** An explainer can use the general vibe: generic, unbranded app windows built in code (a sidebar, a chat box, a file list) stand in for real screens, and the callouts point at them. A product demo or promo always needs my real recordings.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). The face opens the video (a split screen: a cream panel of menu words with green ticks and red crosses on the left, the presenter on the right), returns between chapters, and sits in a rounded card in the lower right over some screen steps. This style is screen-share heavy: tell me in stage 1 it works best with my screen recordings or screenshots.

**Does not make:** Thought leadership and testimonial (it is built around a screen being used), and social short (the callouts are too small to read on a phone). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's long YouTube tutorial. Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the split-screen hook with ticks and crosses, the dark numbered-cards title card, a dark chapter card, a screen with a callout box and "Example 1 | Expense Report" pills, the presenter, a mono SKILLS card counting up, and a slow zoom into a prompt box | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, put the screen in the top 60 percent (cropped to the area that matters) and the face under it; callouts grow 1.5 times. For 4:5, crop the screen to the middle and keep the face card in the lower right.
- **Presenter shots.** A bright, warm home office: a slatted wooden wall, a shelf, a microphone on an arm, a soft key light. The person centred, chest up.
- **Split-screen hook.** A cream panel `#F9F8F4` on the left half with three or four menu words in grey; the active one sits in a white rounded pill, and a round green tick `#22C55E` or red cross `#E5484D` pops in beside each. Question marks can scatter around a word.
- **Title cards.** Near-black `#0F0F0F`. A chapter name in small spaced mono capitals, white, top centre ("CORE CAPABILITIES", "PERSISTENT MEMORY"), then a grid of dark rounded cards `#1A1919` with small orange numbers `#E8892B` (01, 02, 03...) building one by one, or a row of outlined circles 1 to 10 filling orange with a counter under them ("TEACHING 3 / 10"). A big chapter opener can add a white line icon, a bold condensed title and thin orange diagonal lines.
- **Screen steps.** The recording fills the frame, often in a rounded window on a grey `#7C7C7A` backdrop. The part that matters is boxed with a 3 px yellow-orange outline `#F2B33D` with rounded corners, a small dot on the box and a thin line to a white caption card with dark text ("100+ receipts that are a mix of PDFs and JPEGs").
- **Pills.** Bottom left, two white rounded rectangles side by side with black text: the example number and its name ("Example 2" | "Processing PDFs"). Also used for a tip number ("#3" | "It burns through tokens").
- **Face card.** The presenter in a rounded rectangle (about 15 percent of the frame width) in the lower right, with a soft shadow.
- **Words on the face.** A big two-line caption over the presenter in white with key words in orange, for a main takeaway.

### On-screen type (set in code)

- **Fonts:** Inter for captions, pills and screen notes; JetBrains Mono (or Space Mono) in capitals for chapter titles and counters; a bold condensed sans (Oswald) only for a chapter opener.
- **Sizes (1920x1080):** chapter titles about 34 px mono capitals with wide letter spacing; card numbers about 20 px mono orange; captions about 30 px Regular on white cards; pills about 28 px; big face captions about 56 px.
- One caption at a time. Pills stay up for the whole example.

## Motion and pacing

- **Chapters.** Hook, title card, then one chapter per feature: a dark mono title card, then screen steps with the face between them.
- **Screen steps.** The recording plays at real speed or slightly faster; the frame slowly zooms (to about 130 percent) toward where the action is, then eases back out. The callout box draws on with the line and caption a beat later, and leaves when the step is done.
- **Cards.** Numbered cards and circles build one at a time, about a third of a second apart; the counter ticks with them.
- **Pills** slide up from the bottom edge and stay.
- **Cuts.** A new shot about every 6 seconds on average. Hard cuts between face and screen; a quick crossfade between two screens of the same step.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 8 s | Split screen: menu words on cream, the presenter on the right; ticks, a cross and question marks pop in |
| 8 to 19.5 s | Dark title card: "CORE CAPABILITIES" and numbered cards building in two rows |
| 19.5 to 20 s | Cut to the presenter's face card over a behind-the-scenes shot |
| 20 to 25 s | A chapter opener: gear icon, bold title, thin orange lines; then a light app screen |
| 25 to 30 s | A folder in a rounded window, a callout box with a line to a white caption, two pills in the corner |
| 30 to 34 s | The presenter talking |
| 34 to 39 s | "SKILLS": ten outlined circles filling orange one by one, a counter under them |
| 39 to 44 s | A slow zoom into a prompt box as it fills with text |

The full inspiration video is 19 minutes with a hard cut about every 6 seconds. Speaking pace was not measured (no transcript in the cloud); aim for a calm, clear 150 to 165 words a minute.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Friendly teacher. Slow down on each instruction ("click here, then here").
- **Music:** `sounds/music.ogg`. A soft, low bed ("A Day In, Night Out"). Keep it about 24 LU under the voice; it should almost disappear during instructions and lift a little on title cards.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `click.ogg` | A click in the recording, a tick or cross popping in | about 22 dB under the voice | "soft short mouse click" |
| `highlight.ogg` | The callout box drawing on | about 22 dB under | "gentle UI select blip, 0.1 s" |
| `pill.ogg` | A pill label or caption card arriving | about 20 dB under | "small soft pop" |
| `card.ogg` | Cut into a chapter title card | about 20 dB under | "soft UI switch, 0.2 s" |
| `tick.ogg` | Numbered cards and circles building (one per item) | about 24 dB under | "tiny wooden tick" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open with the split-screen hook: name three or four options and mark which one the video is about. Then a title card listing the chapters.
3. One chapter per feature or step. In each, say what you will do, then do it on screen with one instruction per sentence, then one line on why it matters. Mark which line each callout and pill goes with.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. Check every screen step has a recording from me; list any that are missing and wait.
2. List every shot: its line, its type (FACE, title card, screen step), the recording and time range it uses, and every callout and pill on it.
3. Make one still per shot: a frame from the recording with the callout box, line, caption and pills drawn on in HTML; the title cards at full size.
4. Compare the stills with `examples/keyframes/` and `reference/frames/`: one callout at a time, the box hugs the thing, the caption is short.
5. Lay them out as a numbered sheet with the HeyGen cost for the face share.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face spots with HeyGen from the same audio.
3. Cut each screen recording to its line, speed up dead time (loading, typing) to 2 to 4 times, and add the slow zooms.
4. Render the callouts, pills and title cards as transparent overlays in headless Chrome, timed to the words, and composite them.
5. Add the face card over screen steps where the script says so, then the sounds and music.
6. Watch every callout at full size: each box must sit exactly on its target for its whole time on screen.

## Do's and don'ts

- Do box exactly the thing the voice names, at the moment it names it.
- Do keep the pills up for the whole example so the viewer knows where they are.
- Don't stack two callouts at once.
- Don't leave long loading waits in; speed them up.
- Don't copy the inspiration's set, face, logo or chapter names.

## Checks

- Every screen step has a callout or a zoom that shows where to look.
- Every chapter opens with a title card.
- No callout drifts off its target during a zoom.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
