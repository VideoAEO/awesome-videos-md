# Dusk Lounge video style

A cinematic, documentary-feel explainer. The presenter is filmed like an interview, sitting cross-legged in a warm living room with violet and blue light on the wall behind, framed off-centre, from two camera angles. Graphics are frosted-glass cards and pills floating over a violet-to-cyan gradient, with glowing teal icons, a frosted 3D stack of cards, and captions that build word by word at the bottom of the frame. Short stock clips of people at work cut in between. It suits thought leadership and big-picture explainers that should feel premium.

## At a glance

| | |
|---|---|
| **Good for** | Thought leadership, big-picture explainers (what a trend means, how to think about a new tool), keynote-style talks and brand films, 8 to 20 minutes, and testimonials filmed as interviews. |
| **Not good for** | Step-by-step software tutorials (the screens are stylised, not real), cheap fast shorts. |
| **Best audience** | Professionals and leaders: executives, managers, consultants, educators. Premium, documentary taste. |
| **Pros** | Looks like a high-end documentary. Frosted graphics feel modern and calm. Word-by-word captions keep viewers watching. |
| **Cons** | Most expensive look: two face angles, stock footage and many graphic builds. Needs a warm, well-lit set behind the face. |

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
| Frosted cards, pills, icons, captions and every word | **Code: HTML and CSS in headless Chrome** (Playwright), with `backdrop-filter: blur` for the frosted glass over a gradient | Required, free |
| The frosted 3D card stack | **Blender**, for a stack of thick translucent slabs on a tray seen at an angle (an exact, repeatable 3D object) | CSS 3D transforms in the browser. Flatter glass, still reads |
| Teal icons | **OpenArt** (or a similar image tool) for soft glossy 3D icons, or free line icons in a teal circle | Line icons in code |
| Stock clips (people at work, offices) | Free stock video from Pexels or Pixabay | Skip them; use more graphic beats |
| Presenter face | **HeyGen** Avatar 6 at 1080p: my own digital twin, for the face share I picked in stage 1 | Leave the face out and run the overlays full screen over a still of the set, or film yourself. The video loses the talking-to-camera trust the style is built on |
| Sound effects | The set in `sounds/`: tap, whoosh, word, rise. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed, with word timings. If HeyGen renders the face, give it this same audio so the lips match | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Manrope (free, Google Fonts) | Free |

Only Claude and the free tools are required. HeyGen is the one paid tool that matters most here, because the face is the point of the style; everything else has a free route.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** thought leadership, explainer (including tutorials), promo (brand film), testimonial.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Thought leadership | None | Logo; any figures, with sources |
| Explainer | None. Screens are frosted, simplified cards drawn in code | My own screenshots, which are redrawn as frosted cards |
| Promo (brand film) | A logo, and two to four product screenshots (1600 px wide+) to redraw as frosted cards | Footage of the team or office |
| Testimonial | Real filmed interview footage of the customer, seated, 1920x1080+, at least 2 minutes; their name and role | B-roll of their workplace |

**General vibe (no screenshots):** Explainer and thought leadership need no screenshots: product screens are always redrawn as frosted, simplified cards (a prompt box, a menu with a cursor). A promo needs my real screenshots to redraw; a testimonial needs real interview footage.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. Rendered with HeyGen Avatar 6 at 1080p, the most expensive part of the video: check the current per-minute price with HeyGen before rendering and give the rough cost of each choice (the face share times the video length). This style is built around the presenter: a seated interview framing, off-centre, with a second tighter angle to cut to. HeyGen renders one angle per spot; make the second angle by cropping a 4K render. About 30 percent face or more suits it. This style is not screen-share heavy.

**Does not make:** Product demo (the screens are stylised, not real step-by-step) and social short (the slow interview pacing is too calm for a feed). Suggest a style from `styles/index.md` that does.

## Reference images

This style was added from a long YouTube explainer. Nothing in this folder was made with the prompt yet: the example is a 44 second reel cut from the inspiration video (its first 20 seconds, then one moment per editing move).

| Folder | What is in it | How to use it |
|---|---|---|
| `examples/preview.mp4` | A 44 second reel of the inspiration video, 16:9, 720p, with its own voice and sound: word-by-word captions over the seated presenter, a chat box typing on white, flip-calendar stock shots, a frosted menu with a big cursor on violet, two teal icon cards with "vs", meeting stock shots with a big caption, tokens turning into binary on a frosted card, a network of teal worker icons, a frosted 3D card stack, and the presenter from a second angle | Watch it first, start to end. It is the source of truth for the look, the layouts and the pacing. Copy how it is edited, never what it says |
| `examples/keyframes/` | Six frames from the reel, one per moment (`01` to `06` at 2, 12, 23, 29, 35 and 41 s) | Check every still and shot you make against them |
| `reference/frames/` | Four more finished frames with words on screen (at 6, 17, 26 and 38 s of the reel) | The target for type size, colours, where words sit and how little text there is |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

**Copy the look, not the content.** Every frame here comes from another creator's video. Never put them, their words, their logo, their face or their set in a video: build your own graphics in this style and use my own face.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080, the presenter in the right or left third. For 9:16, centre the presenter and stack captions low; graphics scale to 90 percent width. For 4:5, crop to the middle.
- **Presenter shots.** A warm living room at dusk: a sofa, plants, lamps, wall art, a deep violet-blue light `#382888` washing the wall behind and warm skin light in front. The person sits cross-legged on a chair, casual jacket, looking slightly off-lens like an interview. Two angles: a wide (knees up) and a close (chest up).
- **Gradient stage.** A smooth gradient from deep violet `#65348B` through lavender `#A98EBA` to a soft cyan `#7BCEE5`, sometimes with faint circuit lines. Never flat.
- **Frosted cards.** White at about 20 to 30 percent opacity with a strong background blur, 24 px rounded corners, a 1 px white edge and a soft glow. Menus, prompt boxes, labels and comparison pairs live on them.
- **Teal icons.** Rounded square tiles in frosted glass holding bright teal icons `#3FD6C6` (people, hard hats, gears), linked by dotted lines with a small "vs" or label between.
- **3D stack.** A few thick translucent slabs stacked on a grey tray, each with a line icon and a short title, seen at an angle on white. Used for chapter lists.
- **Captions.** A line at the lower third in white with a soft shadow, building word by word; the newest word is larger or slightly blurred as it lands. Big moments use huge white capitals across the middle ("BOARDROOMS").
- **Stock clips.** Warm, real people at work: meetings, laptops, phone calls. Graded warm to match the room.

### On-screen type (set in code)

- **Font:** Manrope (a free, rounded geometric sans) for everything.
- **Sizes (1920x1080):** captions about 44 px SemiBold; big capitals about 110 px Bold; card text about 30 px; labels on teal pills about 24 px white on `#3FB8C8`.
- Captions carry the spoken words, four to eight at a time; key words can be struck through in red `#E5484D` when the voice corrects them.

## Motion and pacing

- **Fast for an interview.** A new shot about every 3.5 seconds: face (two angles), gradient graphics, stock clips and white screens alternate briskly.
- **Captions** build word by word on the voice.
- **Graphics** float in with a gentle scale and blur-in; cards drift slowly; the camera pushes through the gradient. A big cursor glides to a menu item and clicks with a small bounce.
- **Two-angle edit.** Cut between the wide and close angle on sentence breaks.
- **Transitions.** Hard cuts, with a soft blur dissolve into graphic stages.

**What the reel in `examples/preview.mp4` shows** (the first 20 seconds of the source, then one moment per editing move):

| Reel time | Move |
|---|---|
| 0 to 2.5 s | The seated presenter; a caption builds word by word at the bottom |
| 2.5 to 6 s | A chat box typing on white, an answer appearing |
| 6 to 7.5 s | Flip-calendar stock shots |
| 7.5 to 11 s | Presenter, then a frosted menu on violet with a big cursor clicking the last item |
| 11 to 15 s | Two teal icon cards on violet with a dotted line and "vs" |
| 15 to 20 s | Presenter with a caption; meeting stock shots with huge white capitals |
| 20 to 25 s | Teal word pills over a frosted card turning into tokens and binary |
| 25 to 30 s | A network of teal worker icons around a glowing chip on a circuit gradient |
| 30 to 35 s | The presenter talking |
| 35 to 40 s | A frosted 3D stack of chapter cards on white, then the presenter |
| 40 to 44 s | The presenter from the other angle with an end caption |

The full inspiration video is 13 minutes with a cut about every 3.5 seconds. Speaking pace was not measured (no transcript in the cloud); aim for a measured, thoughtful 140 to 160 words a minute.

## Sound

- **Voice:** ElevenLabs voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), newest model, default settings, normal speed. Thoughtful and warm, like a professor in conversation. Leave short pauses before big lines.
- **Music:** `sounds/music.ogg`. A soft, emotional ambient bed ("Another August"), about 22 LU under the voice, lifting on stock-clip montages.
- **Sound effects:** small and sparse. A presenter style lives on the voice; effects only mark a graphic arriving or a scene change, never every word.

| File | What it is for | Level | Prompt for a custom ElevenLabs version |
|---|---|---|---|
| `tap.ogg` | A frosted card or icon tile landing, the big cursor clicking | about 22 dB under the voice | "soft glassy tap, airy" |
| `whoosh.ogg` | Cut into a gradient stage, a big word arriving | about 18 dB under | "short soft air whoosh" |
| `word.ogg` | Teal pills or a big caption word popping in (once per group, not per word) | about 24 dB under | "tiny soft pop" |
| `rise.ogg` | The 3D stack rising, a network lighting up | about 20 dB under | "soft rising UI swell, 0.3 s" |

The sources and licences are in `sounds/README.md`. All are public domain (CC0) and none is shared with another style.

## Build steps

### Stage 2: the script (text only)

1. Write it as one person talking to camera: short spoken sentences, "you" and "I", one idea per paragraph. Mark each line as FACE (the presenter on camera) or a graphic beat (say which beat from "Look"), keeping the FACE share I picked in stage 1.
2. Open with a bold, slightly surprising claim in a caption, then show the stakes with stock clips and a big word.
3. Build the argument in three to five chapters, listed once as the frosted 3D stack. In each chapter, one graphic beat (frosted cards, teal icons, a "vs" pair) per idea, with a stock clip where a real-world scene helps.

Then stop and wait for my yes.

### Stage 4: the storyboard

1. List every shot: line, type (FACE wide, FACE close, gradient graphic, white screen, stock clip, 3D stack), length.
2. Draw one still per graphic beat at full size in HTML (and Blender for the stack), and pick the stock clips (source links).
3. Compare every still with `examples/keyframes/` and `reference/frames/`: frosted glass with real blur, teal icons, violet-to-cyan gradients, warm room behind the face.
4. Lay them out as a numbered sheet with the HeyGen and stock costs.

Then stop and wait for my yes.

### Stage 6: the final video

1. Make the voice-over with Bill and get word timings.
2. Render the face spots with HeyGen in 4K if you can, and cut a wide and a close angle from them.
3. Render every graphic beat in headless Chrome (and the stack in Blender), timed to the words, and the word-by-word captions as transparent overlays.
4. Grade stock clips warm, cut everything together, add the sounds and music, and encode.
5. Watch it through once at full size.

## Do's and don'ts

- Do keep glass frosted (real blur), never flat white boxes.
- Do cut between two face angles on sentence breaks.
- Don't show real people's faces in stock clips without a licence that allows it.
- Don't copy the inspiration's set, face, words or logos.

## Checks

- Captions match the voice word for word.
- Every frosted card shows real blur over a gradient.
- Stock clips have licences recorded.
- Face share matches what I picked.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
