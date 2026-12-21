# Ember Cloud video style

A warm, modern launch film for an AI or workflow product. It opens on a drifting watercolour sky in orange, red and cream; a crisp white prompt card pops onto the clouds and a request types into it. Then it cuts to a calm light-grey working canvas where the product does the work: a typing word with a gradient caret, a checklist of steps appearing line by line, a list of options rolling past a selected one, nodes and connector lines spreading across the canvas, generated pictures landing in place, and a big moodboard pulling back. It closes back on the clouds with the logo. It suits a launch or demo of any tool that turns a request into results.

## At a glance

| | |
|---|---|
| **Good for** | AI and automation product launches, "type a request, get a result" demos, workflow or agent tools, 30 to 60 seconds. |
| **Not good for** | Thought leadership with no product, testimonials, physical products, very long tutorials. |
| **Best audience** | Marketers, creators and product teams buying AI tools; tech-savvy buyers who like a polished, warm look. |
| **Pros** | The warm sky makes the open and close memorable and is easy to brand. The canvas shots are mostly type and simple cards drawn in code, so they are cheap and sharp. Shows the product working, not just a promise. |
| **Cons** | The watercolour sky is best made with an image tool; the code version is a softer stand-in. Needs real results (pictures, clips, outputs) to show what the product made. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/ember-cloud
```

Then open and look at every image in `styles/ember-cloud/reference/` and pull a few frames from `styles/ember-cloud/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/ember-cloud/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The watercolour sky | **OpenArt** (or a similar image generator): one wide still of the clouds, then image-to-video for a slow drift | The code clouds in `kit/ember.py` (layered noise in the warm colours, drifting). Softer and flatter, still reads warm |
| Prompt card, checklist, option list, nodes, canvas and every word | **Code: HTML, CSS and JavaScript in headless Chrome**, or Python with Pillow starting from `kit/ember.py` | Required, free |
| The results the product makes (pictures, clips) | My own outputs from the product. For an explainer, **OpenArt** for a few example results | Required for a promo or demo; generic grey placeholder cards otherwise |
| Sound effects | The set in `sounds/`: typing, click, pop, whoosh, rise. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record it yourself, or no voice (the style has none) |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | 4 to 8 real results the product made (pictures, short clips or outputs, 1080 px+), 2 or 3 screenshots of the product's main screens (1600 px wide+), a logo, the example request to type | Brand colours (the sky can be tinted toward them); the list of steps the product runs |
| Product demo | A screenshot or screen recording of each step (1600 px wide+), the real request and the real result, a logo | Timings of each step |
| Explainer | None in the general vibe: the request, steps and options are written in code and results are generic cards or generated examples | My own outputs, a logo |
| Social short | None in the general vibe. For my own product: 2 or 3 results and a logo | Logo |

**General vibe (no screenshots):** an explainer or social short needs no screenshots: the prompt card, checklist, option list and node canvas are plain, unbranded interface pieces built in code, and results are soft gradient placeholder cards or a few generated examples. A promo or product demo always needs my real results and screens.

**Does not make:** thought leadership or testimonial (it always shows a request turning into results, and has no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up product, Quillo). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (23 s, 16:9, with the style's music and sounds) | Watch it first. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move: `01` request on the sky, `02` plan, `03` huge typed line, `04` option list, `05` node chain, `06` logo on the sky | Check every frame you make against them |
| `kit/` | Working drawing code for the style (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920), the prompt card sits in the middle at 85 percent of the width; canvas shots show one column of items at a time and the node map runs top to bottom. For 4:5 (1080x1350), the 16:9 layout cropped to the middle. Sizes below are for 1920x1080; scale them to the short side.
- **The sky.** Soft watercolour clouds filling the frame: deep red `#BF332D`, red-orange `#DC502F`, orange `#D87048`, peach `#E08E60` and cream `#F3ECE7`, with soft edges, soft periwinkle `#8C86B8` patches in the shadows and a visible film grain over everything. It drifts slowly. It opens and closes the film, and frames the prompt card. If I said yes to a site's brand, tint the sky toward its warmest colour; keep it a sky of soft clouds.
- **The prompt card.** A crisp white card, 16 px corners, a soft warm shadow, about 40 percent of the frame wide: a small label with the agent's name and a chevron at the top, a light grey input line with the request, a round send button.
- **The canvas.** A flat light grey `#EEEEEE` (or pure white for a dialog), no texture. On it: one huge word typing with a gradient caret (a short vertical bar from yellow to orange to red), a checklist whose lines fade in one by one with small round icons, a list of options rolling vertically with the chosen one dark and the rest faded, white node cards joined by thin grey curved lines, a soft gradient orb while something generates, and finally a pull-back over a moodboard of many results.
- **Results.** Real pictures and clips, crisp, in small rounded cards (12 px corners) on the canvas; once, one result fills the frame as a full-bleed clip with a small pill label ("Original", "Polished") to compare versions.
- **Words.** Dark grey `#222222` on the canvas, muted `#969696` for the faded lines, white only on the logo over the sky.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts): Regular for most text, Medium for labels. The huge typed word is Inter Regular. If I said yes to a site's brand and its font is free, use that.
- **Sizes (1920x1080):** the huge typed word about 150 px; checklist and option lines about 28 to 32 px; card text about 20 to 22 px; the logo over the sky about 64 px.

## Motion and pacing

- **Calm but busy:** a new beat every 1.5 to 3 seconds; something is always typing, rolling or appearing.
- **How it is timed** (49 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1.5 s | The product name types on the sky |
  | 1.5 to 6 s | The prompt card springs in on the sky; the request types |
  | 6.3 s | Cut to the grey canvas: a huge word types with a gradient caret |
  | 8 to 11 s | A checklist of the steps the agent will run fades in line by line |
  | 11 to 13 s | A list of tools rolls past; one is chosen |
  | 13 to 17 s | Node cards appear, a result fills a card, connector lines spread |
  | 17 to 20 s | The node map pulls back; more results land on it |
  | 20 to 24 s | A result fills a card full size; a new request changes it |
  | 24 to 32 s | A dialog asks a choice; a voice list rolls; an audio clip card appears |
  | 32 to 35 s | A full-bleed result clip with "Polished" vs "Original" pills |
  | 35 to 40 s | A collage of results, then a pull-back over the whole moodboard |
  | 40 to 42 s | A soft gradient orb pulses on white |
  | 42 to 49 s | Back on the sky: a small prompt card, sparks drifting, the logo |

- **Cards** spring in from 90 to 100 percent scale in 0.35 seconds. **Typing** runs at about 18 letters a second for the request and about 15 for the huge word, whose last five letters run from dark brown through orange to yellow next to the caret while the line slides left to keep the caret near the right edge. **Lists** roll vertically with eased motion, faded above and below the chosen line.
- **Transitions:** hard cuts between the sky and the canvas; inside the canvas, the camera pans and pulls back smoothly instead of cutting.
- **The sky** drifts sideways about 2 percent of the width a second, never still.

## Sound

Target sound: about -14 LUFS, music-led (a bouncy electronic groove near 103 BPM), no voice, and about 15 clear sound effects a minute: a soft swish on the cut from sky to canvas, small whooshes as cards move, and bright clicks and sparkles as the logo lands. Typing and pops sit low under the music.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as friendly, light and curious, like showing a colleague something new. By default, ask me whether I want a voice: the style also works with music only.
- **Music:** one bouncy, upbeat electronic groove, no vocals. Use `sounds/music.ogg` (59 seconds, loop it for longer films) unless I ask for a new one. With no voice, about -16 LUFS; with a voice, about 10 LU under it.
- **Sound effects:** small interface sounds on every appearance. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Typing | The request and the huge word typing (cut to length) | "Soft, quick laptop typing, close, dry" |
  | Click | The send button, a choice being picked | "A tiny soft click" |
  | Pop | Cards and nodes springing in, results landing | "A soft round pop, short, friendly" |
  | Whoosh | Cuts between sky and canvas, the pull-backs | "A short soft air swish" |
  | Rise | The orb pulsing, a result being generated | "A short rising shimmer, warm" |

- **Mix:** effects 16 to 22 dB under the music (or the voice); typing the quietest. Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the film as beats: the name, the request (one sentence, as a user would type it), the steps the product runs (three to five short lines), the choices it offers, the results, the close. Keep every fact from my source. If I want a voice, add one short spoken line per beat at about 140 words a minute. Show it as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per beat: sky or canvas, what types or appears, the results shown, the camera move, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** One sky still and one drift clip with an image tool (or the free code sky), plus any generated example results. Say the total and offer the free route.
4. **Sky.** Generate the still with this prompt, then a slow drift with image-to-video:

   > Soft abstract watercolour clouds filling the frame, deep red, red-orange, warm orange, peach and cream, gentle violet in the deepest shadows, soft edges, airy, painterly, calm. No text, no objects, no horizon.

5. **Sheet.** One frame per beat, numbered, with the line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Frames.** Build canvas shots in HTML and CSS (or `kit/ember.py`), at 30 fps; composite the prompt card over the sky clip; place my results in their cards.
7. **Check frames.** Compare with `examples/keyframes/`: the canvas is flat grey, cards are crisp, typed text finishes before each cut.
8. **Sound.** Place the effects from `sounds/`, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do open and close on the warm watercolour sky, and keep it moving.
- Do keep the canvas flat light grey with plenty of air.
- Do show the product working: a request, its steps, its results.
- Do let lists roll and cards spring.
- Don't put the sky behind the canvas shots, or the canvas colours on the sky.
- Don't use dark mode, neon or glass effects.
- Don't crowd the canvas until the final pull-back.
- Don't copy another brand's name, request, model names, voices or results. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/ember-cloud/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's names, requests or results.
- The sky drifts in every sky shot and has no hard edges or banding.
- Every typed line finishes and holds at least 0.4 seconds before the cut.
- Every result shown is mine (or a clearly generic example in the general vibe).
- Every on-screen word is spelled right and no text is cut off at the video's size.
- The final file plays from start to end with sound.
