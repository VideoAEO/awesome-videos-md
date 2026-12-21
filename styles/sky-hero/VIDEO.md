# Sky Hero video style

A bright, airy product hero film. The stage is near-white with a faint sky-blue wash, a single thin line of type floats in the middle where one or two words are filled with a soft blue gradient, and between the lines the product itself glides through the air: it opens, turns, rises from below, slides off the edge and fills the frame in a slow close-up of its finish. Short full-colour moments (the screen showing real work, a glowing chip on deep blue) break up the white. Calm, premium and spare. It suits a hardware or device launch, or any physical or very visual product with a few headline features.

## At a glance

| | |
|---|---|
| **Good for** | Product launches and promos for physical products, devices and visual software, feature roll calls ("Three finishes", "21 days"), 30 to 60 seconds. |
| **Not good for** | Talking points, tutorials, testimonials, anything without a strong hero product picture. Long explanations: there is never more than one short line on screen. |
| **Best audience** | Consumers and professionals who buy on looks and specs: hardware, consumer tech, design-led products. |
| **Pros** | Looks like a top-tier brand launch. Lines are short and set in code, so they are sharp and easy to change. One product picture can carry a whole film with different angles. |
| **Cons** | Needs a clean, high-quality product picture or 3D model, which is the hard part. White stages show every flaw in a cut-out. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/sky-hero
```

Then open and look at every image in `styles/sky-hero/reference/` and pull a few frames from `styles/sky-hero/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/sky-hero/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| The product flying, opening and turning | **Blender**, with a 3D model of the product (or a simple box and screen built from my photos): an object that must stay identical from every angle and an exact camera path are Blender's job | **OpenArt** image-to-video from my product photo for each move. Without either: my product photos cut out and moved in 2D (slide, rise, slow scale), which loses the turning and opening |
| Product cut-outs and close-ups | My own product photos (cut out with rembg), or **OpenArt** for extra angles and macro shots that match them | My photos only |
| Every word, the stage and compositing | **Code: Python with Pillow and NumPy**, starting from `kit/sky.py` | Required, free |
| Screens shown on the product | My screenshots, mapped onto the screen in code | Required for a promo |
| Sound effects | The set in `sounds/`: whoosh, glide, chime, tap. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings. Optional: the style has no voice | No voice, or record it yourself |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | 3 to 6 product photos on a plain background (2000 px+ on the long side: front, side, three-quarter, a close-up of the finish), or a 3D model (GLB, OBJ or USDZ); a logo; 4 to 8 feature lines with their real figures | 2 to 4 screenshots to show on the product's screen; the colour names and hex codes of each finish |
| Product demo | The same product photos or model, plus a screenshot or short screen recording of each feature shown (1600 px wide+) | A real photo of the product in use |
| Social short | 2 or 3 product photos (2000 px+) or a model, and a logo | Feature lines |

**General vibe (no screenshots):** a social short can use the general vibe: one hero object drawn or generated as a clean, unbranded shape (a slim device, a bottle, a box) with no screens. A promo or product demo always needs my real product photos or model.

**Does not make:** explainer, thought leadership or testimonial (the style shows a product, not an idea, and has no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product, Nimbus Fold). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (23 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds and how the cuts land on the music |
| `examples/keyframes/` | Six frames from it, one per scene | Check every still and shot you make against them |
| `reference/frames/` | Five frames with words on screen | The target for type: size, weight, position and how few words there are |
| `kit/` | The drawing code | Start from this code. Adapt it; do not start from scratch |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080, with lines centred and the product centred or entering from an edge. For 9:16 (1080x1920), lines sit in the upper third and the product in the lower two thirds, entering from the bottom; close-ups crop tighter. For 4:5 (1080x1350), the 16:9 layout with the product at about 70 percent of the width. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** Plain near-white `#F6F6F6` in every line shot. Product shots add a sky-blue wash `#D0E9F6` in soft diagonal bands from one top corner that drift slowly; it can also grow in behind a tagline.
- **Lines.** One short line at a time (one to five words), centred, in a dark near-black `#1A1C20`, medium weight (never light, never bold). One or two words, or the whole line, turn into a blue gradient that runs across the whole line, light `#8FBEDC` on the left through `#4E78A6` to navy `#1B365D` on the right; the gradient keeps sliding slowly while the line holds. If I said yes to a site's brand, the gradient runs between two tints of its main colour.
- **One big line.** Once in the film, a line is set huge (150 to 190 px) and runs off both edges, holds 0.3 s, then shrinks to line size in about 0.6 s while it turns blue, leading into the colour moment.
- **The product.** Clean, studio-lit, no props, with a long soft shadow below it when it floats. It enters from the bottom or the side, opens, turns or tilts, and leaves off an edge. Close-ups crop into the edge, the hinge, the ports or the finish so tight that it becomes an abstract shape.
- **Colour moments.** Between white shots, a few full-colour frames: the product's screen showing real work, filling most of the frame at an angle; a key part in extreme close-up on a deep blue field (`#0F1F5C` to `#05062A` at the corners) with light moving across it. These are the only dark or saturated frames.
- **End.** The product name in the line style, the product floating open once more, then the logo alone on the stage.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter Medium (500, free, Google Fonts), the closest free match to the style's neutral sans, which is set in a medium weight. If I said yes to a site's brand and its font is free, use that.
- **Sizes (1920x1080):** feature lines about 56 to 64 px; the product name about 80 px; the one big line about 150 px.
- **Spacing:** generous; the line never takes more than 60 percent of the width except the one big line.

## Motion and pacing

- **A calm rhythm:** a new shot about every 1.5 to 3 seconds, alternating line, product, line, product. Product shots last longer than line shots.
- **How it is timed** (45 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1 s | The product name, dark on white |
  | 1 to 3.5 s | The tagline: words pop in, close up and turn blue while the sky wash grows |
  | 3.5 to 6.6 s | The product shoots in edge-on, opens in the air, hangs, whips off the frame |
  | 6.6 to 10.7 s | A feature line (a count and one blue word); two versions of the product side by side |
  | 10.7 to 16 s | A line naming a finish; a close-up of the product in that finish |
  | 16 to 18.6 s | A line that builds out of scattered pixels; the screen at an angle, full colour |
  | 18.6 to 21.4 s | One huge line that shrinks into place; the colour moment on deep blue |
  | 21.4 to 25 s | A feature line; the screen showing real work at an angle |
  | 25 to 31.5 s | A figure that counts up; more work on screen; a feature close-up |
  | 31.5 to 39.5 s | Another feature on screen; a line; edges and a detail in extreme close-up |
  | 39.5 to 45 s | The product name, the product floating open, the logo |

- **Lines:** each word pops in (1 to 2 frames) 0.15 to 0.25 s after the last, with wide gaps; the gaps then close up in about 0.5 s while the words turn from dark to the gradient one after another. A line can also build out of scattered pixels in about 0.8 s. A figure counts one step every 0.09 to 0.13 s. Lines leave on a hard cut.
- **The product** shoots in from an edge in about 0.4 to 0.5 s with heavy motion blur and slows, opens in about 1 to 1.2 s on one smooth ease while it turns, hangs for about a second, then leaves off an edge in 0.1 to 0.3 s, blurred. No bounce.
- **Cuts** are hard between shots, with an occasional quick white flash (2 frames) into a colour moment.

## Sound

Target sound: music only, about 75 beats a minute, -14.8 LUFS. Some peaks are the track's own accents; on top sit about 9 soft effects in 45 seconds (a whoosh as the product leaves the frame, short swishes as screens sweep in and a counter ticks), 9 to 15 dB above the music. There is no voice.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as warm, unhurried and quietly proud, one feature per line, leaving gaps. By default, ask me whether I want a voice at all: the style works with music only.
- **Music:** one light, airy, uplifting bed, no vocals, gentle pulse. Use `sounds/music.ogg` (34 seconds, loop it for longer films) unless I ask for a new one. With no voice, normalise it to about -16 LUFS; with a voice, about 12 LU under the voice.
- **Sound effects:** sparse and soft. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Glide | The product rising or gliding through the frame | "A soft, smooth air glide, half a second, gentle" |
  | Whoosh | The product leaving off an edge, the one big line | "A very short light air swish" |
  | Chime | A gradient word arriving, a colour name | "A tiny clean glass chime, soft, high" |
  | Tap | The product clicking shut or a port in close-up | "A soft muted tap on aluminium" |

- **Mix:** effects 18 to 24 dB under the music (or the voice). Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the lines: the product name, a tagline, then 4 to 8 feature lines, each with its key word marked for the gradient and the real figure kept from my source, then the name again. Next to each line, name the product shot that follows it (which angle, which move). If I want a voice, write one short spoken line per feature at about 130 words a minute. Show me the lines and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: line or product, the angle and the move, the length, which word is in the gradient, the sound. Save it as `storyboard.md`. Check that every product shot has a photo, a model or a planned generated angle.
3. **Cost check.** Blender costs only render time; OpenArt image-to-video costs credits per clip. Say which route, how many clips and the total, and offer the free 2D route.
4. **Sheet.** One frame per shot, numbered, with the line and move under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Product shots.** Render each move in Blender (studio light from above, white world, soft contact shadow) or generate it with image-to-video from my photo, with this prompt, changing only the move:

   > The product [MOVE, e.g. rises slowly edge-on and opens] floating in a bright, near-white studio with a faint pale sky-blue light from the top corner, soft long shadow below, clean premium product film, smooth slow camera. No text, no logos, no hands, no props.

   Regenerate any clip that changes the product's shape, adds props or text, or jitters.
6. **Frames.** Build every line shot with `kit/sky.py` at 30 fps, composite product clips onto the same stage so the white matches, and map my screenshots onto the screen.
7. **Check frames.** Compare with `examples/keyframes/` and `reference/frames/`: stage colour identical across shots, gradient words readable, no edge halo on cut-outs.
8. **Sound.** Place the effects from `sounds/` on the moves, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage near-white with the faint sky wash in every white shot.
- Do keep lines short, thin and centred, with one or two words in the blue gradient.
- Do let the product move slowly and smoothly, and crop close-ups until they become shapes.
- Do keep the colour moments few, so they hit.
- Don't add props, hands, people or backgrounds behind the product.
- Don't use bold or heavy type, or more than one line at once.
- Don't bounce or spin the product.
- Don't copy another brand's product, names, figures or lines. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/sky-hero/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's product, names or lines.
- The white stage is the same colour in every white shot, with no visible banding.
- Every figure on screen comes from my source.
- The product keeps its exact shape in every shot.
- Every on-screen word is spelled right and no line is cut off at the video's size.
- The final file plays from start to end with sound.
