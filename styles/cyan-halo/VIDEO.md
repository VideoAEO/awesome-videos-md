# Cyan Halo video style

A software launch that swings between two stages. One is a near-black room ringed by a soft glow that drifts from indigo to cyan, where a question types into a white box, words drift in from a blur and the logo breathes. The other is bright white with cyan light in the corners, where one big word sits beside small icons and light app cards lie tilted in 3D. Screens break into square pixels to get from one to the next.

## At a glance

| | |
|---|---|
| **Good for** | Software and AI launches, feature announcements and "ask it anything" demos, 20 to 90 seconds. |
| **Not good for** | Talking-head videos, tutorials and long text on screen. |
| **Best audience** | Buyers and users of B2B software, on a home page, LinkedIn or a launch post. |
| **Pros** | Looks like a big launch film but is drawn entirely in code, so every word and screen stays sharp. No image tool needed. |
| **Cons** | Needs a clear question-and-answer story and a few product steps to shine. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/cyan-halo
```

Then open and look at every image in `styles/cyan-halo/reference/` and pull a few frames from `styles/cyan-halo/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/cyan-halo/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Halo, words, chat box, 3D cards, pixels | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Sound effects | The set in `sounds/`: whoosh, click, shimmer. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| People reading messages (optional) | Your own footage or free stock (such as Pexels) | Leave them out, as in our example |
| Assembly | ffmpeg, Python with OpenCV, the Manrope and Inter fonts (in `kit/`) | Free |

Only Claude and the free tools are required. No image or video model is needed. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the question a user would ask it, its answer, three or four steps it takes, and 2 or 3 app screenshots (1600 px wide or more) | Brand colour, real figures for the counter |
| Product demo | The same, plus the flow you want shown, step by step, with a screenshot of each step | A screen recording of the flow |
| Explainer | None in the general vibe: the question, the steps and the result, told with plain cards | A logo |
| Social short | None in the general vibe | A logo |

**General vibe (no screenshots):** an explainer or social short can use plain, unbranded cards and a made-up list screen. Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean light cards so the text stays sharp when the camera moves.

**Does not make:** thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up win-back messaging app called "Kettlewing", used by a climbing gym. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (20 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Five moves caught halfway | The target for the landing word, the typed close-up, the pixels, the dropping cards and the spinning mark |
| `kit/` | The code for all six moves | Start from this code. Change the words, cards and colours; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story, my product and my question, not our climbing gym and win-back app.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, keep the halo round (not stretched), put the chat box in the lower third and stack the cards top to bottom. Sizes below are for 1920x1080; scale them to the short side.
- **The dark room.** A near-black middle `#06051D` ringed by a soft glow: indigo `#4F4BD6`, blue `#2D89D8` and cyan `#22D3E0` at the rim. The glow is never still: it breathes and drifts from indigo to cyan during each scene. Only one thing sits in the dark middle at a time: a box, a line or a logo.
- **The white stage.** Pure white with soft cyan light in one corner and violet in the opposite one. One big word with two or three small things beside it: an icon tile, a pill of round faces, a glossy check badge.
- **App screens.** Light grey `#F6F5F8` with white cards, corners about 20 px, a thin coloured bar or label and one bold line each. They lie back in 3D (tipped back 40 to 56 degrees, turned 12 to 18 degrees), never flat and full-screen for long.
- **The chat box.** A wide white box with rounded corners, a mic icon and a round send button in the accent colour.
- **Colour jobs.** Accent `#5B57D9` for buttons, the answer bubble and icon tiles. Lines on the dark run in one gradient from cyan `#22D3E0` through `#6E8CF5` to violet `#8B7CF6`. Ink `#14142B`. On app cards, small step colours are fine: green for a trigger, amber for a wait, the accent for a message. If I said yes to a site's brand, swap the accent for it and keep the halo colours.
- **Faces** are round gradient discs or my own photos, never made-up photos of real-looking people.
- **Words are never drawn by an image or video model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fonts:** Manrope (free, Google Fonts) for headlines, Inter (free) for the chat box and app cards.
- **Big word on white:** Manrope Bold, about 190 px, ink, tracking about -0.045 em.
- **Line on the dark:** Manrope SemiBold, 110 to 120 px, the cyan-to-violet gradient across the whole line.
- **Typed question:** Inter Medium, about 30 px (huge in the opening close-up). The newest few letters carry the gradient as a trail.
- **Product name:** Manrope ExtraBold, about 95 px at the end, white beside the mark, with a light sweep across it.
- **App cards:** Inter SemiBold, 20 to 24 px.

## Motion and pacing

- **Things drift in from a blur and settle.** Nothing pops in hard except the icon tile, and settled words never move.
- **The question:** starts in a huge close-up on the box and types at 15 to 17 letters a second. After about a second, a hard cut out to the whole box, low on the dark with the glow behind it.
- **Send:** a cursor flies in, the send button lightens as it is pressed, and the answer grows out of the button in about 0.6 seconds while the box sinks and blurs away.
- **Pixels:** square pixels (about 24 px) flicker over the bottom of the frame, the answer breaks into tiny squares in about 0.1 seconds, and they fly across and stack into a new screen (a phone or a panel) in about 0.8 seconds. It fills with an indigo-to-cyan wash, then its content fades up row by row.
- **Tilted flow:** the whole canvas lies back in 3D; each card drops in from a blur about 0.5 seconds apart, a violet glint sweeps across it as it lands, the joining lines draw in just before each card, and the camera drifts along with the build.
- **Big word:** lands from a stretched blur (about 3 times as wide) in about 0.3 seconds. The icon tile pops with a springy overshoot and its line icon draws itself; the pill of faces unrolls sideways in about 0.4 seconds; the second word drops in letter by letter, about 0.05 seconds apart; the check badge flips in.
- **Line on the dark:** words drift in from the right out of a 10 px blur, one every 0.25 to 0.33 seconds.
- **Counter:** a white card springs up, a number runs up for about 1 second and settles, with a slight push in.
- **Close:** the mark spins in from a blur in about 0.45 seconds, the halo breathes twice and swings from indigo to cyan, the name types with a light sweep, then the line and the web address fade up.
- **Between scenes:** the old scene pushes in and softens for 0.2 seconds while the next one comes up. Into the pixels it is a plain cut, because the pixels pick up where the answer ends.
- **Pacing:** a new idea every 2 to 5 seconds. Over 60 seconds: the big word, the question and its answer, the pixels into a screen, one or two tilted flows, a line and a counter, then the close.

## Sound

Music does most of the work. Our example has seven soft effects in 20 seconds.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as calm and sure.
- **Music:** bright electronic, about 110 beats a minute, no vocals. Use `sounds/music.ogg` (the beat kicks in 6 seconds in) unless I ask for a new one. Start it so the beat comes in on the cut to the question. With a voice, keep it about 14 dB quieter than the voice.
- **Sound effects:** few and soft.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | The big word landing, the box sinking, the pixels flying | "A short soft air swish, no tone" |
  | Click | The send button, a card landing, the counter switch | "A soft dry interface click, no tone" |
  | Shimmer | The logo at the end, once | "A short soft bell shimmer with a little echo" |

- **Mix:** about -14 LUFS, true peak -1.5 dB or lower. Effects sit 17 to 25 dB under the music's level.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: one big promise (two or three words), the question a user asks and its short answer, the steps the product takes (three or four, two to five words each), one result line with a number, then the name, a one-line tagline and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: dark or white stage; the words; what moves; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** This style needs no image or video credits. Tell me that, plus the voice cost if there is one, and wait.
4. **Sheet.** Render one frame per shot from the kit pages with my words (`python3 cap.py <move> <seconds> check <frame>`), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Moves.** Adapt the pages in `kit/`: `lockup`, `ask`, `pixels`, `flow`, `count`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it. Add or drop moves to fit the script; a longer video repeats `flow` and `count` with new cards.
6. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
7. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`). Line the beat up with the question, then add the few effects.
8. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the dark middle clean: one box, one line or one logo at a time.
- Do let the glow change colour slowly during each dark scene.
- Do start a typed question in a huge close-up, then cut out to the whole box.
- Do lay app screens back in 3D and drop the cards in one by one.
- Do switch to the white stage for a big word with two or three small icons.
- Do use square pixels to get from one screen to the next.
- Don't fill the dark with long paragraphs. Short lines read best.
- Don't let the glow sit still; a static ring looks like a vignette filter.
- Don't show a flat, full-screen app screenshot for long. Tilt it, crop it or move over it.
- Don't use more than one bright accent besides the halo colours (small step colours on app cards aside).
- Don't copy the example's climbing gym, app, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/cyan-halo/) again and compare: every move in your video matches its clip there.
- The glow moves in every dark scene and never shows banding.
- The question types at an even speed, and the cut from the close-up to the whole box is clean.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Words on the dark read at phone size, and no card text is too small once tilted.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
