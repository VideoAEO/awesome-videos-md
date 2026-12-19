# Candy Gradient video style

A bright, soft-focus product film. Frosted glass windows float over vivid, slowly shifting colour gradients (aqua, lime, lavender into violet), each with a calm serif title, while glossy 3D icons drift in and out of focus around them. Then the camera pushes right into the product until one panel, one menu or one sentence fills the frame and the change happens up close. It suits a feature launch for a writing, productivity or AI tool.

> **Credit.** This style is inspired by [Adapt Your Writing for Any Style With Grammarly's Paraphraser Agent](https://www.youtube.com/watch?v=a2nYw3gao7E) by Grammarly. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Feature launches and product demos for software that works on documents, writing, notes or AI assistance; explainers of one feature; social shorts; 30 to 60 seconds. |
| **Not good for** | Data-heavy products, dark or serious brands, testimonials, long tutorials, and products with no light-mode UI. |
| **Best audience** | Knowledge workers, students, marketers and teams buying productivity and AI writing tools. Fresh, optimistic, consumer-friendly taste. |
| **Pros** | Looks premium and modern with very little: a gradient, one glass window and a push-in. The macro push-ins make small UI changes easy to see. Gradients and glass are cheap in code. |
| **Cons** | The floating glossy icons need an image tool for the best result. The UI must be light mode. Real screens must be recorded cleanly for the extreme push-ins. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/candy-gradient
```

Then open and look at every image in `styles/candy-gradient/reference/` and pull a few frames from `styles/candy-gradient/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Product screens | **Your own screen recordings** (best) or full-size screenshots, light mode, placed inside the frosted windows | Required for promo and product demo; explainer and social short use generic documents built in code |
| Floating glossy icons | **OpenArt** (or a similar image generator): glossy, soft, candy-like 3D icons (a speech bubble, a pencil, a spark, a magnifier, a shield) on a plain background, cut out | Drawn in code as soft glossy blobs (`kit/frost.py`, `blob()`). The video loses the playful 3D objects and feels plainer |
| Gradients, frosted glass, every word and camera move | **Code: Python with Pillow and NumPy**, starting from `kit/frost.py` | Required, free |
| Sound effects | The set in `sounds/`: shimmer, whoosh, click, select. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Light-mode screen recordings of each feature (two to four, 1920x1080 or larger) or screenshots 1600 px wide or more, and a logo | Brand colours for the gradients; the call to action |
| Product demo | A light-mode screen recording of the flow, 1920x1080 or larger, recorded slowly, and a logo | A list of the clicks |
| Explainer | None: generic documents and menus drawn in code | Screenshots to show my product; a logo |
| Social short | None in the general vibe; for my product, one or two recordings | Logo |

**General vibe (no screenshots):** explainer and social short need no screenshots: the glass windows hold generic, unbranded documents built in code (a serif title, grey text lines, a side rail of round tool icons, a small menu).

**Does not make:** thought leadership (the look is about a product changing a document, not an argument) or testimonial (faces appear only as small profile photos). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (50 seconds, 16:9, 720p, with its own music and sound) | Watch it first: the gradients shift and the push-ins are the style |
| `examples/keyframes/` | Six key frames: glossy icons drifting, a glass document on aqua, layered windows on a dark teal, a document on violet, a menu close-up, icons scattering at the end | Check every still and shot you make against them |
| `reference/inspiration/` | Fourteen frames across the whole video | The target for gradient colours, glass, icon gloss and depth of field |
| `reference/frames/` | Four frames with words: a serif title in a glass window, layered windows with titles, a menu close-up, an accepted suggestion close-up | The target for type: serif titles, small UI text, green highlights |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, words, screens, footage, faces, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: one glass window centred at about 60 percent of the width. For 9:16 (1080x1920), the window fills about 88 percent of the width in the middle, icons above and below; push-ins work the same. For 4:5 (1080x1350), the window at about 85 percent of the width. Sizes below are for 1920x1080.
- **Gradient stages.** Every scene sits on one smooth two-colour vertical gradient that drifts slowly: aqua `#22F7EC` into pale mint `#DDFCF8`; lime `#EAFF83` into cream `#FBFCF1`; periwinkle `#A1B2EB` into violet `#9D55DE`; ice white `#FBFCFF` into pale blue `#D3E2F9`; once, a deep blue-teal for contrast. Gradients cross-fade from one to the next as the scene changes.
- **Frosted glass windows.** Rounded (about 28 px corners) panels that blur the gradient behind them, with a white veil about 60 percent opaque, a bright 1 to 2 px white rim and a soft shadow. Inside: a document with a serif title, grey text lines, and a slim rail of round green tool icons on the right. Several windows can stack at different depths, the far ones blurred.
- **Glossy icons.** Candy-like 3D objects (speech bubble, pencil, spark, magnifier, shield, a smiling face) in mint, teal, violet and yellow, soft and shiny. They float in the foreground and background with depth-of-field blur and drift slowly.
- **Close-ups.** The camera pushes in until a menu, a highlighted sentence or a pop-up card fills most of the frame; the rest of the screen blurs away. Suggested changes glow in green `#15A37F`.
- **Colour count.** One gradient pair per scene, white glass, dark ink, green. If I said yes to a site's brand, its colours become the gradient pairs and the accent replaces the green.
- **End.** The icons burst out from the centre and drift, then settle around my logo on ice white with one line and the URL below.

### On-screen type (set in code)

- **Fonts:** a classic serif for document titles (Fraunces or Libre Caslon, free; Liberation Serif as a fallback) about 56 to 72 px Regular in `#2A2F36`; Inter for UI text and the end card.
- **UI text:** real words only in close-ups (about 22 to 32 px); in wide shots, text is grey placeholder lines.
- **Typing:** a title types in letter by letter with a thin caret (about 15 characters a second).
- **End card:** the line about 30 px Medium, the URL about 20 px, centred under the logo.

## Motion and pacing

- **Always floating.** Windows drift up and tilt slightly (up to 8 degrees in 3D); the camera never stops. A scene lasts 3 to 6 seconds.
- **Push-ins.** The camera pushes into the product in one smooth move over 1 to 2 seconds, from the whole window to one menu or line, with the edges blurring. Pull back the same way.
- **Gradient changes.** The background cross-fades to the next gradient during a move, not on a cut.
- **Clicks.** The cursor glides, clicks; a menu opens with a soft scale from 96 to 100 percent; a suggestion card fades up; accepted text turns green and settles.
- **Icons** drift in parallax, pass close to the lens (heavily blurred), and burst out at the end.
- **How the inspiration is timed** (50 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2 s | Glossy icons orbit and pass the lens on white |
  | 2 to 6 s | A slim tool rail opens into an empty glass document; a caret |
  | 6 to 11 s | Aqua, lime, deep teal: the same window with different titles, a profile photo, the gradient shifting |
  | 12 to 14 s | Many windows layered at depth, icons floating, a paper plane |
  | 14 to 21 s | Violet: a document fills with notes |
  | 22 to 34 s | Push into the tool rail, a menu opens, a style is picked, sentences highlight |
  | 35 to 38 s | A suggestion card; accept; the line turns green |
  | 39 to 42 s | Pull back over layered documents |
  | 43 to 50 s | Icons burst out, the logo, one line and the URL |


## Sound

I could not listen to the inspiration's audio and could not transcribe it. What is below comes from its loudness peaks matched to the frames.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. Direct it as light, warm and clear, a little playful. Short sentences, room for the push-ins. About 140 words a minute.
- **Music:** one gentle, dreamy, light bed with soft keys, no vocals. Use `sounds/music.ogg` (4 min 8 s) unless I ask for a new one; trim it. About 15 LU under the voice.
- **Sound effects:** light and glassy, on clicks, menus and the icons, about one every 1 to 2 seconds. Use the set in `sounds/` (`shimmer.ogg`, `whoosh.ogg`, `click.ogg`, `select.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Shimmer | Icons drifting in, a suggestion appearing, text turning green | "A short soft glass shimmer, bright, delicate" |
  | Whoosh | A push-in or pull-back, a gradient change | "A soft, smooth air whoosh, half a second" |
  | Click | The cursor clicking | "A tiny soft mouse click" |
  | Select | A menu item highlighting, a style picked | "A short soft UI select tick" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Shimmer about 20 dB under the voice, whoosh about 20 dB under, click about 22 dB under, select about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 140 words a minute: the everyday task (one line), the feature named (one line), two or three lines that each match one push-in, and the close. Keep every fact in the source. Under each line, note the gradient and the close-up. Show it to me as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Scenes of 3 to 6 seconds: the voice line, the gradient pair, the window and what is in it, the push-in target, the icons in shot, and the sound. Save it as `storyboard.md`.
3. **Cost check.** With OpenArt, each floating icon is one image (usually four to six). Look up the credit cost, tell me the total, and offer the free code blobs.
4. **Icons.** Generate each icon on a plain white background and cut it out, giving two or three frames from `reference/inspiration/` as a style reference. Prompt: "Glossy soft 3D icon of [SUBJECT], candy-like smooth plastic, rounded, pastel [COLOUR], gentle studio light, plain white background, no text, no letters, no logo." Regenerate any with text, hard edges or a busy background.
5. **Sheet.** Build one frame per scene with `kit/frost.py`, on one sheet, numbered, with the line and push-in under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings, and time each push-in to start on its line.
7. **Frames.** Render at 30 fps: `stage()` gradients cross-fading, `frosted_card()` windows (blur the real background behind each one every frame), my recordings inside the windows, icons in parallax with depth blur, push-ins as smooth scale moves with sub-pixel `place()`.
8. **Check frames.** Compare with `examples/keyframes/` and `reference/`. Fix glass that looks like flat white, gradients that band, close-ups where the text is soft, and any icon with text on it.
9. **Sound.** Place the effects, add the music, and mix.
10. **Deliver.** One MP4 at the size I chose, 30 fps, H.264 at a high bitrate (gradients band when compressed hard), AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep one gradient pair per scene and cross-fade between them.
- Do blur the real background through every glass window.
- Do push in until the one change fills the frame.
- Do keep icons soft, glossy and out of focus when near the lens.
- Don't use dark UI, hard shadows, flat icons or busy backgrounds.
- Don't cut hard between gradients.
- Don't copy the inspiration's logo, icons, product or document text. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names or screens.
- Gradients are smooth with no banding in the final file.
- Every glass window shows the blurred stage behind it.
- Every close-up's text is sharp and readable.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
