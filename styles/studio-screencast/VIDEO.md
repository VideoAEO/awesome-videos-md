# Studio Screencast video style

A classic, polished software tutorial. A presenter sits in a dark, moody studio lit by warm practical lights, and the video cuts to full, light-mode screen recordings that glide and zoom toward whatever is being clicked, with a soft cursor highlight and almost no added graphics. The product name can appear once as a big white wordmark beside the presenter, and a lower third asks you to follow at the end. It suits a product tutorial where the screen is the hero and the presenter is the trusted guide.

## At a glance

| | |
|---|---|
| **Good for** | Product tutorials and demos, feature walkthroughs, sponsored product videos, 5 to 15 minutes. |
| **Not good for** | Topics with nothing on screen, thought leadership, fast social shorts, testimonials. |
| **Best audience** | Software users and buyers who want to see it working: office workers, small-business owners, IT and operations. |
| **Pros** | Simple and trusted: the real product does the selling. The fastest style to make once the recordings are good. Very few graphics to build. |
| **Cons** | Depends entirely on clean recordings. Can feel plain without good zooms. The presenter needs a dark, well-lit set (HeyGen). |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/studio-screencast
```

Then open and look at every image in `styles/studio-screencast/reference/` and pull a few frames from `styles/studio-screencast/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Screen recordings | **My own screen recordings** of every step (1920x1080 or larger, light mode, cursor visible) | Required for product demo and promo; generic screens built in code for an explainer |
| Zooms, cursor highlight and assembly | **ffmpeg** or **Python with Pillow and NumPy**, for smooth eased zooms and pans and a soft yellow cursor halo | Required, free |
| Wordmark and lower third | **Code: HTML and CSS in headless Chrome** (Playwright) | Required, free |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: click, zoom, open. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Inter (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** product demo, explainer (including tutorials), promo.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Product demo | A screen recording of every step shown, in order, 1920x1080 or larger, light mode, cursor visible; the product logo | My social handles for the end lower third |
| Explainer | Screen recordings if I want to show my product; otherwise none | Logo |
| Promo | Three to five screen recordings of the best features (1920x1080+), and a logo | Call to action |

**General vibe (no screenshots):** An explainer can use the general vibe: clean, unbranded light-mode app screens built in code (a prompt box with a soft blue glow, a settings list, a spreadsheet) stand in for real ones. A product demo or promo always needs my real recordings.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). The presenter opens the video, returns between sections and closes it, always full frame in a dark studio, never as a small card over the screen. This style is screen-share heavy: tell me in stage 1 it works best with my screen recordings or screenshots.

**Does not make:** Thought leadership, testimonial and social short (it needs a screen to show, and the screens are too detailed for a phone). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a creator's YouTube product tutorial. Nothing in this folder was made with the prompt yet: the example is a 45 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 45 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: the presenter with a big product wordmark, screen recordings gliding between views, a prompt box with a soft blue glow, a connectors list, a document card floating on grey, a spreadsheet with a chart, and the closing lower third | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, crop each recording to the area being used (zoomed to fill the width) with the presenter shots cropped to the face. For 4:5, crop to the middle.
- **Presenter shots.** A dark studio: black shelves with small props, one round warm lamp in the corner, a deep background, a key light on the face. The person sits centred in a plain dark T-shirt, hands visible.
- **Wordmark.** Once, early: the product name in big white type (about 130 px) with its logo, lower left over the presenter. Use my product's name and logo, never another brand's.
- **Screens.** Full-frame light-mode recordings (white `#F9F9F9` and pale grey). The app's own colours only. A prompt or search box may carry a soft pale-blue glow `#D2E3F3`.
- **Floating card.** Sometimes a single document or window floats as a card with a soft shadow on a flat mid-grey `#7A7A7B` backdrop, at about 70 percent size.
- **Cursor.** A soft yellow halo `#F7D44C` at about 40 percent opacity around the cursor, with a small pulse on each click.
- **Lower third (end).** A thin red slash and a row of small white social icons with "FOLLOW @YOURNAME" in white capitals, bottom left, over the presenter.
- **No other graphics.** No captions, no titles over screens, no stickers. The screen is the hero.

### On-screen type (set in code)

- **Font:** Inter (or the product's own free UI font) for the wordmark text and the lower third.
- **Sizes (1920x1080):** wordmark about 130 px Medium; lower third about 30 px capitals.
- Words on screen are the product's own. Nothing else.

## Motion and pacing

- **Long shots, moving camera.** A hard cut only about every 35 seconds on average; movement comes from zooms and pans inside the recording: ease in toward the area being clicked (to 130 to 180 percent), follow the cursor, ease back out before the next step. Every move is smooth and eased, never a jump.
- **Speed.** Typing and loading are sped up to 2 to 4 times; the result is shown at real speed while the voice reads it.
- **Transitions.** Hard cuts between presenter and screen. A slide or crossfade between two views of the same app.
- **Presenter** shots are locked off and short (3 to 10 seconds) after the intro.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 3 s | Presenter, arms open, in the dark studio |
| 3 to 9 s | The product wordmark appears big and white beside him |
| 9 to 18 s | Screen recordings: a prompt box with a blue glow, a list of connectors, a results table and a spreadsheet, gliding from one to the next |
| 18 to 20 s | Back to the presenter |
| 20 to 25 s | The prompt screen, zooming toward suggestions as the cursor moves |
| 25 to 30 s | A settings view gliding from one tab to the next |
| 30 to 35 s | Document cards floating on grey, opening one after another |
| 35 to 40 s | A spreadsheet with a chart, panning across |
| 40 to 45 s | The presenter with the follow lower third |

The full inspiration video is 9 minutes with a hard cut about every 35 seconds, and the presenter speaks at about 175 words a minute (measured from its transcript).

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Clear, upbeat, practical, like a good teacher. About 170 words a minute.
- **Music:** `sounds/music.ogg`. A light, steady bed ("Balance"), about 24 LU under the voice. It can come up for the wordmark and the end.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `click.ogg` | Clicks you want the viewer to notice (not every click) | about 24 dB under the voice | "soft real mouse click" |
| `zoom.ogg` | A big zoom or a slide between views | about 22 dB under | "very short soft swish" |
| `open.ogg` | The wordmark appearing, a floating card opening | about 20 dB under | "gentle UI open sound" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open on the face: what the viewer will be able to do by the end, and the product name (the wordmark beat). Then the sections in the order a new user would do them.
3. In each section, one instruction per sentence, said as the cursor does it. Mark which recording and time range goes with each line.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. Check every step has a recording; list any missing and wait.
2. List every shot with its line, its recording and time range, and its zoom target (which area, how far).
3. Make one still per shot: the frame at its most zoomed-in point with the cursor halo.
4. Compare with `examples/keyframes/` and `reference/frames/`: light screens, no added text, a dark studio for the face.
5. Lay them out as a numbered sheet with the HeyGen cost for the face share.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face spots with HeyGen from the same audio, on a dark studio background.
3. Cut each recording to its line, speed up dead time, then add eased zooms and pans and the cursor halo (render at 2x and scale down so zooms stay sharp).
4. Add the wordmark and the end lower third, the sounds and the music, and encode.
5. Watch every zoom at full size: text must stay sharp and the move must not jerk.

## Do's and don'ts

- Do zoom to where the action is, every time something is clicked.
- Do keep the screen clean: no captions, no stickers.
- Don't use another brand's wordmark or the inspiration's set.
- Don't zoom so far that the text blurs; record at a higher resolution if needed.

## Checks

- Every click the voice mentions is visible and zoomed toward.
- No zoom is a jump cut.
- Screen text is sharp at full size.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
