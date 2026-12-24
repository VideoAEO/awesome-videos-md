# Graphite Plane video style

A quiet software launch in the dark. A graphite product window lies on a tilted plane under one low light, and everything outside that light falls to black. The camera drifts slowly, a request types itself, answers sharpen out of blur, and the film ends on a ring mark and the product name with a cold lilac glint.

## At a glance

| | |
|---|---|
| **Good for** | Software launches, AI features, product updates and home-page films, 20 to 60 seconds. |
| **Not good for** | Bright or playful brands, tutorials with many steps, talking-head videos. |
| **Best audience** | Software buyers and teams, on a launch post, LinkedIn, a release note or a home page. |
| **Pros** | Looks expensive and calm with nothing but code: no image or video model. Music only, so no voice is needed. |
| **Cons** | Every video in this style is dark and quiet. Needs a few product screens to redraw, and it suits few words per scene. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/graphite-plane
```

Then open and look at every image in `styles/graphite-plane/reference/` and pull a few frames from `styles/graphite-plane/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/graphite-plane/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the font, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full script from my content and show it to me as text: the words on screen for each scene, and the voice lines if I want a voice. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, music and the voice if there is one, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| The tilted plane, the light, the blur, product screens | **Code: HTML and CSS 3D in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Sound effects | None. This style uses music only | Not needed |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, as in our example, or record the script yourself. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Inter font (in `kit/fonts/`) | Free |

No image or video model is needed: every shot is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo or simple mark (SVG, or PNG 1000 px wide or more), two to four features, and two to four product screenshots (1600 px wide or more) to redraw | Brand accent colour, a real request a user would type, real figures |
| Product demo | A screen recording or four to six screenshots of the one flow (1600 px wide or more), and a logo | Real figures for the answer |
| Explainer | None in the general vibe: the idea told with plain made-up panels on the plane | A logo, one or two screenshots |
| Social short | None in the general vibe | A logo, one screenshot |

**General vibe (no screenshots):** an explainer or social short can use plain, unbranded graphite panels: a few tiles, rows and a request box. Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean dark panels in Inter, so the text stays sharp when the camera moves. Never paste a screenshot in.

**Does not make:** thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up delivery operations product called "Orrin". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Five frames of moves caught halfway | The target for the app fading up out of the dark, the request typing, the answer sharpening, the bars growing and the lines running out of the hub |
| `kit/` | The code for all six moves | Start from this code. Change the words, screens and accent; keep the light, the blur, the timing and the easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my screens and my words, not Orrin.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, tilt the plane less, show one panel at a time and put the request box across the middle. Sizes below are for 1920x1080; scale them to the short side.
- **The stage is black.** Pure black `#000000` everywhere outside the light. Never a gradient background, never stars or particles.
- **The plane.** The product window lies on a tilted plane in CSS 3D: perspective about 1500 px, tipped back 40 to 55 degrees, turned 6 to 12 degrees, so its far edge runs off into the dark.
- **One low light.** A single soft radial light falls on the part that matters and fades to black within about half the frame. Everything else is in shadow.
- **Depth of field.** The scene is drawn twice: a blurred copy (about 7 px at full size) under a sharp copy, and the sharp copy shows only through a soft band, so one strip of the plane is in focus and the rest goes soft. Move the band as the camera moves.
- **The product.** Dark graphite panels `#16191C`, lit faces `#1F2327`, hairline borders a little lighter, corners about 12 px. Text in ink `#D3D6D9`, labels in mid grey `#8A9096`, quiet parts in dim `#4E5459`.
- **Colour jobs.** Colour is rare and small: green `#4AA57A` for on time or done, amber `#C9A23E` for late or waiting, coral `#D0674A` for the one problem. Lilac `#ABA8F2` only for the glint on the name and the caret. If I said yes to a site's brand, use its accent for the glint and keep the rest graphite.
- **Words are drawn in code.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter only, free on Google Fonts, in `kit/fonts/` (Open Font License).
- **Product name:** Inter Medium, about 130 px, tracking about -0.03 em, ink, with a lilac glint that sweeps across it once.
- **Closing line:** Inter Regular, about 34 px, mid grey, under the name.
- **Request text:** Inter Regular, about 40 px, ink, with a thin lilac caret.
- **Product text:** Inter Regular to Medium, 18 to 44 px; one big number per scene can go to about 150 px.

## Motion and pacing

- **The camera never stops.** A slow drift the whole time: the plane slides 20 to 40 px and turns 1 to 3 degrees per scene, on a sine ease. Nothing snaps.
- **Things sharpen out of blur.** Each part fades in from about 10 px of blur and 15 px lower, settling in 0.5 to 0.8 seconds, 0.1 to 0.2 seconds apart. Settled words never shake.
- **The app opens:** the window fades up out of the dark, then its header, three summary tiles and the rows sharpen in turn, over about 2.5 seconds.
- **The map:** a hub card sharpens, then five curved lines run out to small cards one by one, 0.22 seconds apart, each taking about 0.7 seconds.
- **The request:** an empty request box with a quiet placeholder; the request types at about 12 letters a second, with a lilac caret; the send key lights, then the box lifts away in about half a second.
- **The answer:** one big count and a short sentence sharpen first, then a grid of small tiles falls into place 0.16 seconds apart, each with one coloured dot. Only the problem tile is coral.
- **The plan:** a title and two lines, then a timeline of bars grows one by one, 0.28 seconds apart, about 0.85 seconds each.
- **The mark:** on black, a ring with a small gap draws in about 0.7 seconds, the name sharpens beside it, the pair slides to centre, the lilac glint crosses the name in about 0.9 seconds, then the closing line rises.
- **Between scenes:** each scene sinks to black over about a quarter second and the next fades up out of the dark. No hard cuts and no wipes.
- **Pacing:** about 4 seconds per scene, 20 to 60 seconds in all. Open on the product, close on the mark, and hold the mark about a second at the end.

## Sound

Music only, low and slow. This style has no sound effects.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as calm and quiet.
- **Music:** slow, soft electronic music with a pulse, no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for a new one. Fade in over about half a second and out over the last two seconds. Let it rise a little as the answer lands and again on the mark. With a voice, keep it about 16 dB quieter than the voice.
- **Sound effects:** none. Don't add clicks, whooshes or typing sounds; the silence of the effects is part of the style.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: the product opening on the plane, one scene that shows what it connects to, the request typing, the answer, what happens next (a plan or a result), then the mark with the name and one short line. Few words per scene. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the words; what moves; the length; where the light and the focus band sit. Save it as `storyboard.md`.
3. **Cost check.** This style needs no credits beyond the voice, if any. Say so, and give the voice cost if there is one.
4. **Screens.** Redraw each of my screenshots as a clean graphite panel in Inter: the few tiles, rows, numbers and buttons that matter, nothing tiny.
5. **Sheet.** One frame per shot, rendered from the kit with my words (`kit/sheet.py` makes the contact sheet), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `drift`, `map`, `type`, `answer`, `plan`, `mark`. Each draws one exact moment with `render(t)`; the timings are in `T` at the top. `gp.js` holds the plane, the light, the two blur layers and the focus band. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py`, as `kit/README.md` shows.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage pure black, with one low light on what matters.
- Do keep one strip of the plane sharp and let the rest go soft.
- Do keep the camera drifting slowly in every scene.
- Do let every part sharpen out of blur.
- Do keep colour small: one coloured dot or bar per item, one coral problem.
- Do end on the ring mark, the name and its lilac glint.
- Don't add sound effects. Music only.
- Don't use bright colours, gradients, glows, stars or particles.
- Don't put more than a few short lines on screen at once.
- Don't use hard cuts or wipes. Scenes sink to black and the next fades up.
- Don't copy the example's product, screens, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/graphite-plane/) again and compare: every move in your video matches its clip there.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`), and nothing just appears: it sharpens, grows or types.
- The edges of every frame fall to black, and one strip of the plane is clearly sharper than the rest.
- Product text inside the focus band reads at phone size.
- Lilac appears only on the name's glint and the caret.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
