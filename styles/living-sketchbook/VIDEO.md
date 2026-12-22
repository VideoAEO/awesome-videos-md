# Living Sketchbook video style

A pen draws a scene on notebook paper, then the drawing turns into a brush painting. One ink line (a rope, a road, a wire) runs through every scene and never turns to paint. Scenes change with paper tricks: a page burns open, paint is brushed away, a sheet rips in half. At the end the pages join into one picture and fold into a paper book. It suits warm brand stories with almost no words on screen.

## At a glance

| | |
|---|---|
| **Good for** | Brand and origin stories, launches with a journey in them, thank-you and year-in-review films, simple explainers told as a story, 30 to 90 seconds. |
| **Not good for** | Screen demos, videos full of numbers, testimonials, and anything that needs a lot of text on screen. |
| **Best audience** | Broad audiences: customers, investors, new hires, anyone watching a brand film on LinkedIn or a home page. |
| **Pros** | Feels handmade and warm. The ink and the paint come from the same shapes in code, so they line up exactly, with no image tool and no footage. |
| **Cons** | One of the slower styles to make and render. Simple shapes work best; people and busy streets are hard without an image tool. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/living-sketchbook
```

Then open and look at every image in `styles/living-sketchbook/reference/` and pull a few frames from `styles/living-sketchbook/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/living-sketchbook/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Ink, paint, paper, fire and camera | **Code: Python with NumPy, OpenCV, Numba and Pycairo**, starting from `kit/` | Required, free |
| People or very detailed places (only if the story needs them) | **OpenArt** or another image tool: make the painting, then trace its main shapes in code for the ink version | Keep to simple shapes: boats, houses, trees, cloth, vehicles, objects |
| Sound effects | The set in `sounds/`: pencil, brush, rip, rustle, fold, ignite, crackle, whoosh. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Edu NSW ACT Foundation font (in `kit/fonts/`) | Free |

Only Claude and the free tools are required. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, explainer, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | The story in three to five scenes, and a logo (SVG, or PNG 1000 px wide or more) for the end title | Photos of real places or objects to draw from, brand colours |
| Explainer | None: each step is one scene on the line | A logo |
| Thought leadership | None: one idea per scene | A logo |
| Social short | None | A logo |

**General vibe (no screenshots):** no type here needs screenshots. This style never shows a screen; if a product matters to the story, draw the object or the place it is used in.

**Does not make:** product demo (no real screens) or testimonial (no faces). Suggest a style from `styles/index.md` that does.

At stage 1, also ask me: **what is the line?** It should belong to the story and be able to cross every scene: a road, a cable, a thread, a river, a delivery route. Suggest two if I have no idea.

## Reference images

The folder holds our own example made in this style, drawn fully in code: a made-up story called "the long way home" (a boat, a lighthouse, a washing line, a cottage). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 16:9, with the style's music and sounds) | Watch it first, start to end: the change from ink to paint is the style |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every still and shot you make against them |
| `reference/frames/` | Five frames: the words on paper scraps, and the changes caught halfway | The target for the handwriting, the ragged brush edge and the burnt edge |
| `kit/` | The drawing code, with our four scenes | Start from this code. Replace the scenes; keep the ink, paint and paper engine |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context. Where a key frame and the video differ, go by the video.

Copy the look, not the content: draw my story and my line, not our boat and lighthouse.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9. For 9:16 and 4:5, draw each scene taller, with the line crossing at about the middle, and stack the final pages top to bottom so the line runs down the screen.
- **Paper.** Cream ruled paper `#F3EEDE` for most pages, pale graph paper `#E4EAEC` for a change. Soft grain, faint lines, slightly tilted.
- **Ink.** Dark outlines `#23222E` drawn two or three times, a little wobbly, with two or three crossed layers of hatching that follow the shape. Colour comes only from ballpoint blue `#2238A0`, red `#A8323C`, green `#2F6E4E` and ochre `#B98A2E`.
- **Paint.** Visible flat brush strokes, big ones first and smaller ones on top, each a little different in colour, following the direction of the thing they paint. Warm against cool: orange `#E07A22` with teal `#1F6470` by day, navy `#1B2560` with small warm lights at night. If I said yes to a site's brand, swap the paint colours for it and keep the paper and ink.
- **Same shapes, both ways.** The ink and the painting are made from one description of the scene, so nothing jumps when one becomes the other.
- **The line** runs through every scene, always in ink, always on top of the paint.
- **Desk.** Torn pages lie on a dark brown desk `#2A1B13`, with white torn edges and soft shadows.
- **No hand and no pen.** Only their soft shadow, with its tip on the end of the ink.

### On-screen type (set in code)

- **Font:** Edu NSW ACT Foundation (free, Google Fonts), the closest match to neat real handwriting.
- **Title words:** ballpoint blue, about 170 px at 1920 wide, one word on each paper scrap, written on in about 0.3 seconds.
- **End title:** off-white on black, all lowercase, about 125 px, written on in about 1.3 seconds, with a short red underline. My logo and URL can follow it.
- **Nothing else.** No captions or labels unless I ask. Longer messages go in the voice-over.

## Motion and pacing

- **Drawn, not filmed.** Drawings change slightly every second or third frame (10 to 15 a second), slower on held pages. The camera is always smooth at 30 frames a second.
- **Draw:** the line comes first, close up, in about 1.7 seconds; the camera pulls back with a 0.4 second blur; outlines then hatching fill the scene in about 1 second.
- **Ink to paint:** grey strokes sweep in from one side, full colour about 0.2 seconds behind. 0.7 to 1.5 seconds in all.
- **Burn:** the page dims by about 40%, a hole opens where the light will be and grows slowly then fast (0.7 to 0.9 seconds), with a scorched, glowing edge. Night is underneath.
- **Brush away:** strokes sweep corner to corner in 1.3 to 1.6 seconds and take the paint off the ink.
- **Rip:** top to bottom in 0.3 seconds, a white torn edge, the halves slide off in half a second.
- **Day to night:** one shot, under 3 seconds, windows light last.
- **Pages join:** pages land about 0.3 seconds apart, then snap so the line joins up. The camera runs along the line in about 2 seconds: the line stays sharp, the rest smears, and colour floods in behind.
- **Book:** the joined pages fold into a standing paper book in about 1.7 seconds in warm light, colour fills one panel at a time, then a fade to black.
- **Pacing:** a new scene every 5 to 11 seconds: draw (1 to 2 s), paint, hold the painting (3 to 6 s), change. Open with about 4 seconds that show a change straight away. Use a different paper trick for each scene change. Our 37 second example is tighter: 3 to 7 seconds a move.

## Sound

Music and effects, no voice. You hear the materials.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as warm, slow and simple, about 130 words a minute, with room for the drawings.
- **Music:** gentle, a steady pulse at 120 to 144 beats a minute, building, no vocals. Use `sounds/music.ogg` (50 seconds) unless I ask for a new one. With a voice, about 25 dB under it.
- **Sound effects:** about 60 small sounds a minute, thickest while something is being drawn. Each one belongs to a thing on screen:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Pencil | All the time the line or the words are being drawn | "A pencil scratching quickly on paper, close" |
  | Brush | Paint sweeping on or off | "A dry brush sweeping across paper" |
  | Rip | The page tearing | "One sheet of paper ripped in half, close" |
  | Rustle | Pages landing, the torn halves leaving | "A sheet of paper put down on a desk" |
  | Fold | A new sheet sliding in, the book standing up | "A thick page turning" |
  | Ignite, crackle | The page catching fire, then burning | "A small flame catching", "A soft paper fire crackling" |
  | Whoosh | A fast camera move, quietly | "A soft airy whoosh" |

- **Mix:** without a voice, -16 LUFS with a true peak of -2 dB or lower. With a voice, the voice at about -16 LUFS and the effects about 20 dB under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the story as three to five scenes, one or two plain sentences each, and say what the line is in every scene. Add the title (two to five words) and, if I want a voice, the spoken lines. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** For each scene: paper, what is drawn, where the line enters and leaves, the painting's colours, and which paper trick ends it. Never use the same trick twice in a row. Save it as `storyboard.md`.
3. **Cost check.** Everything is drawn in code, so only the voice, custom sounds or an image tool cost credits. Say so.
4. **Draw the scenes.** Write each one as a function in `kit/scenes.py`: `sh()` adds a shape (points, colours, stroke direction, how dark the hatching is), `ln()` a thin line, `twist()` a rope. Bake it with `bake.py` and look at the ink and the painting. Fix the drawing until both read at a glance.
5. **Sheet.** Put the ink and the painted version of every scene on one sheet, numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the functions in `kit/anim.py` (`m_draw`, `m_bloom`, `m_burn`, `m_erase`, `m_dusk`, `m_join`, `m_book`, `m_end`) to my scenes. Check a few still times of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render** at 30 fps, one process per CPU core. Then join with `kit/assemble.py`.
9. **Sound.** Put each effect on the frame where its thing happens, add the music, and mix.
10. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick one line that can run through every scene, and keep it in ink.
- Do show the drawing for a second or two before it becomes a painting.
- Do keep the ink and the painting lined up exactly.
- Do use a different paper trick for each scene change.
- Don't show a real hand or a pen; a soft shadow is enough.
- Don't fade between drawing and painting. Use strokes, tears or fire.
- Don't fill the screen with words.
- Don't let the ink sit frozen while it is being drawn.
- Don't copy the example's scenes, title or story. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/living-sketchbook/) again and compare: every move in your video matches its clip there.
- The line is unbroken in every scene, stays in ink, and joins up when the pages meet.
- Freeze the frame before and after each ink-to-paint change: nothing has moved except the camera.
- The camera is smooth and settled words don't shake (see "Nothing ever shakes" in `playbook.md`). Only the ink and paint texture changes from drawing to drawing.
- The pen shadow's tip sits on the end of the ink in every frame.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right and reads on a phone.
- The final file plays from start to end with sound.
