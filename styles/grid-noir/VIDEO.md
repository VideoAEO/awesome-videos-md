# Grid Noir video style

A fast, moody vertical explainer. Shots swap between grey graph-paper pages and black pages: one black and white cut-out object per shot (an eye, an ear, a brain, a hook), a handwritten script line paired with a bold sans line, one key phrase in red (a red highlighter on grey pages, glowing red on black), and a thin red and teal split on every edge. It suits explainers that break one idea into "why it works" steps, for Shorts, Reels and TikTok.

## At a glance

| | |
|---|---|
| **Good for** | Short vertical explainers that break one idea into steps or reasons ("why your hook fails", "three signs..."). Thought-leadership shorts. |
| **Not good for** | Promos, product demos and testimonials (no screens or real people). Long, calm videos: it is built to be fast. |
| **Best audience** | Social viewers on Shorts, Reels and TikTok: creators, marketers, self-improvement and psychology topics. People who like moody, editorial design. |
| **Pros** | Striking and recognisable: the red and teal edge split and graph-paper pages stand out in a feed. Stills only, no moving clips, so it is cheaper than 3D styles. |
| **Cons** | Needs an image tool. Fast cuts need a tight script. Greyscale with one red can feel heavy for upbeat or playful topics. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/grid-noir
```

Then open and look at every image in `styles/grid-noir/reference/` and pull a few frames from `styles/grid-noir/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/grid-noir/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Images | **OpenArt** (or a similar image generator), with two or three stills from `reference/stills/` attached as a style reference | Required. Every shot is built around a generated black and white cut-out, so without an image tool this style cannot be made |
| Moving clips | Not needed. All motion is drawn in code | - |
| Sound effects | The set in `sounds/`: whoosh, hit, glitch, tick. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, rembg, the fonts Great Vibes and Poppins (in `kit/fonts/`), `kit/draw.py` | Free |

Claude, an image tool and the free tools are required. The other paid tools make it look and sound better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer, social short, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | None. Every picture is generated | Logo for the end card (PNG or SVG, transparent background) |
| Social short | None | Logo |
| Thought leadership | None | Logo; the link to the post the video is drawn from |

**General vibe (no screenshots):** every type here already needs no screenshots. This style never shows product screens.

**Does not make:** promo, product demo or testimonial. This style shows symbolic objects in black and white, never real product screens, product photos or customers' faces. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (our own words, our own OpenArt cut-outs and a made-up product). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (18.6 s, 9:16, with music and sounds) | Watch it first. Pull a frame every fifth of a second around each move to see the word reveals, the glitch cuts and the pace |
| `examples/keyframes/` | Six frames from it, one per move | Check every still and shot against them: the grey page, the grid, the cut-out, the two fonts, the red word, the split edges |
| `reference/stills/` | Three raw subject stills made with OpenArt | Give two or three to the image tool as a style reference for the photo look |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and product are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. The style is made for vertical 9:16, 1080x1920. For 16:9 (1920x1080), put the words in the left 45 percent and the cut-out on the right, with the grid behind the cut-out only. For 4:5 (1080x1350), keep the 9:16 layout with the words in the top quarter and the cut-out a little smaller. Type sizes below are for a short side of 1080 px.
- **Two kinds of page, alternating every one to three shots.**
  - **Grey page:** light grey paper, `#E1E1E1` in the middle, darkening to about `#707070` at the edges with a strong vignette. A graph-paper grid (2 px lines, `#464646` at about 25 percent, cells about 65 px) sits behind the cut-out only, not across the whole frame. Sometimes small dots, crosses and thin construction lines around the cut-out, like a technical drawing.
  - **Black page:** `#000000` to `#141414`, with a soft grey spotlight behind the subject or two or three thin white light streaks crossing the frame.
- **One subject per shot.** A black and white photo cut-out, high contrast, a little halftone or film grain, centred in the lower two thirds. Symbolic objects carry the idea: body parts (an eye, an ear, a brain, a hand), tools and everyday things (a hook, a puzzle piece, a diamond, a cassette, a filing drawer, pinned paper notes). People only from behind, as silhouettes or as hands.
- **Decorations** around the subject: hand-drawn black arrows pointing at it, soft black ink petals or blobs creeping in from a corner, and a thick black curved band crossing a corner.
- **The signature: a red and teal split on every edge.** After everything is drawn, shift the red channel about 5 px one way and the blue channel the other (3 to 4 px at 720 wide), so every edge has a thin red fringe on one side and teal (`#2EC4C4`) on the other. On a glitch cut it jumps to 15 to 25 px for two or three frames.
- **One accent colour: red** `#BD0006`, glowing to `#E0101A` on black. Only the key phrase is red. Everything else is greyscale. If I said yes to a site's brand, its main colour replaces the red.
- **Grain:** fine film grain over every frame (noise of about 7 levels).
- **End card:** a grey page with the call to action in Poppins Bold and the web address, two simple outline icons (for example chat bubbles) sliding in from the corners.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Two fonts in one line.** A handwritten script for the soft lead-in words (Great Vibes, about 90 px at 1080 wide), and a bold rounded sans for the hard words (Poppins Bold, about 70 px). For example "He forces your brain" in script above "to process two signals" in Poppins.
- **Key phrase in red,** two ways: on a grey page, a red highlighter box behind the words with the words in black; on a black page, the words themselves in red with a soft red glow (blur about 14 px).
- **Colour:** ink `#141414` on grey pages, `#EBEBEB` on black pages. Words that are leaving go grey.
- **Few words at once.** 2 to 6 words on screen. Never a paragraph. A tiny grey block of fine print (Poppins Medium, about 18 px, four lines) may sit beside the subject as texture.
- **Position:** centred, in the top third (the first line at about 14 percent down), above the subject.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Poppins Bold. The script font stays.

## Motion and pacing

- **Fast.** A new shot every 1.5 to 3 seconds (about 2.1 on average). Shorter shots near the end.
- **Word reveals:** words arrive one at a time with the voice: from a blur of about 16 px to sharp with a fade and a small rise of about 10 px, in 0.25 seconds. Each word arrives light grey and darkens to ink over about 0.25 seconds, so the line reads as it is spoken. Over an object, words can also drop in tilted about 14 degrees and a little large, settling flat in about 0.2 seconds. The script line arrives first, then the bold line. The red highlighter box wipes in left to right in 0.2 seconds; a glowing word fades its glow up over 0.3 seconds.
- **Subjects:** never frozen. A slow push-in of about 5 percent over the shot, plus a small float (a few px up and down) or a slow turn (an eye that rolls, a hook that swings, a reel that spins).
- **Decorations:** arrows draw on in about 0.35 seconds each, petals and the corner bands slide in from off-frame in about 0.3 seconds (ease out), light streaks sweep across.
- **Cuts:** mostly hard cuts on a word. Two or three per video are glitch cuts: the red and teal split jumps wide for two or three frames, with a small sideways jolt. One or two whip pans with heavy motion blur. Swap the page type (grey to black) on the big turns of the script.
- **Close:** cut to the end card; the call to action arrives word by word; hold about 2 seconds.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, conversational library voice and tell me which. Direct it as someone explaining a clever trick to one friend, quick and sure. About 155 words a minute. Get word-level timings with it.
- **Music:** one dark, low, steady bed with no vocals. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 17 LU under the voice, ducked further whenever the voice speaks, with a fade in and out.
- **Sound effects:** use the set in `sounds/` (`whoosh.ogg`, `hit.ogg`, `glitch.ogg`, `tick.ogg`). Less is more: about one sound every 2 to 3 seconds, never every word.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Whoosh | Most cuts and every whip pan | "A short fast swish of air, quick and clean, no tone" |
  | Hit | The swap to a black page on the biggest turn, and the end card. At most two per video | "A deep low boom, round and dark, fading over two seconds" |
  | Glitch | Each glitch cut, on the frame the split jumps wide | "A short digital glitch stutter, three tiny crackles" |
  | Tick | A red key phrase landing, at most once every few shots | "A tiny dry tick, very short and soft" |

  Put each effect's loudest point exactly on the frame where the cut or the word lands.
- **Mix:** voice normalised to about -15 LUFS. Whoosh about 18 dB under the voice, tick about 20 dB under, glitch about 14 dB under, hit about 8 dB under. Then the full mix to -15 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 155 words a minute, in short lines of 3 to 8 words. Open on a claim that turns something the viewer knows on its head ("X is not Y"). Then break the idea into two to four "why it works" steps, then a turn, then the call to action. Keep every fact in the source. For each line mark the soft lead-in (script font) and the hard words (bold), and the one key phrase that goes red. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1.5 to 3 seconds. For each one write: the voice line, grey or black page, the subject, the script line, the bold line, the red key phrase and how it shows (highlighter or glow), the motion, the cut into the next shot (hard, glitch or whip) and which sound lands where. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Each shot needs one image (a shot that repeats a subject can reuse it). Look up the current credit cost, tell me the total, and offer the free route if it is high.
4. **Stills.** Generate one image per shot, 9:16 (or the video's shape). Attach two or three stills from `reference/stills/` to every generation as a style reference, for the photo look only. For a grey page:

   > Black and white photograph, high contrast, fine film grain, slight halftone texture. [THE SUBJECT], isolated as a clean cut-out object centred in the lower middle of the frame, with a soft shadow beneath it. Plain light grey paper background, brighter in the middle and darkening toward the edges like a strong vignette. Lots of empty space above the object. Editorial photo collage look, crisp edges. No colour at all, no text, no letters, no logos, no people.

   For a black page:

   > Black and white photograph, high contrast, deep blacks, fine film grain. [THE SUBJECT], isolated as a clean cut-out object in the lower half of the frame, lit by a single soft grey spotlight from above. Near-black background. Lots of dark empty space in the top half. Moody editorial photo collage look. No colour at all, no text, no letters, no logos, no people.

   Check every still against "Look" (and `examples/keyframes/`). Regenerate any that has colour, a busy background, a clear face, text, or a painted or 3D-rendered look.
5. **Sheet.** Run each still through `kit/draw.py` with its page and words to get a finished frame. Put the frames on one sheet, numbered, with the voice line under each, next to three or four frames from `examples/keyframes/`. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out from the timings when each shot starts and each word lands.
7. **Cut-outs.** Cut each subject off its background (keep the alpha channel, for example with rembg) so the grid and streaks can sit behind it. `kit/draw.py` does this itself if rembg is installed.
8. **Frames.** Adapt `kit/draw.py` to build every frame at 30 fps: the page, the grid or streaks, the cut-out with its push-in and float, the decorations, the word reveals timed to the word timings, the red key phrase, the red and teal split (wide on glitch cuts), the grain, and the end card. `draw.py` already draws one still frame; call its `frame()` with `t` from 0 to 1 across each shot and add the word timing.
9. **Check frames.** Before the full render, render single frames at the busiest moments and check them against "On-screen type" (and `examples/keyframes/`). Fix any text that is cut off, overlaps the subject, or is a different size, weight or position from what this file says.
10. **Sound.** Place the effects from `sounds/` on the cut and word times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one subject, one idea and one red key phrase per shot.
- Do pair a script lead-in with bold hard words in almost every line.
- Do alternate grey and black pages, and swap on the big turns.
- Do put the red and teal split on every frame, and widen it only on glitch cuts.
- Do set every word in code, and keep everything greyscale except the red.
- Do check your stills and frames against "Look" (and `examples/keyframes/`) before you show me anything.
- Don't copy the example's words or product. Copy the look.
- Don't show a clear real face, a real logo or a real product screen.
- Don't use colour photos, 3D renders, illustrations or busy backgrounds.
- Don't put more than six words on screen at once, or more than one red phrase.
- Don't hold a shot longer than about 3 seconds, and don't let anything sit frozen.
- Don't put a sound on every cut or every word.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/grid-noir/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and "On-screen type" (and look like the same series as `examples/keyframes/`).
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- The only colour is the red key phrase and the red and teal edge split.
- No shot holds a still frame; something moves in every shot.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- No real logo, clear face or product screen appears.
- The final file plays from start to end with sound.
