# Mono Collage video style

A fast, vertical explainer in black and white. Every shot is one surreal photo cut-out (a person with a monitor for a head, a marble bust, a giant chess piece) on warm off-white paper, with a short bold line of words above it. It suits short punchy arguments for Shorts, Reels and TikTok: a claim, a contrast, a list of three, a turn.

> **Credit.** This style is inspired by a short vertical promo by [Solution Wagon](https://www.solutionwagon.com). All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Short vertical arguments and explainers: a claim, a contrast, a list of three, a turn. Thought-leadership shorts from a blog post. |
| **Not good for** | Promos, product demos and testimonials (no screens, products or clear faces). Long videos. |
| **Best audience** | Social viewers on Shorts, Reels and TikTok, especially business, productivity, careers and opinion content. People who like clean, editorial, magazine-style design. |
| **Pros** | Clean, witty and easy to read on a phone. The surreal photo twists make an idea memorable. Stills only, so cheaper than moving-clip styles. |
| **Cons** | Needs an image tool, and the surreal subjects take careful prompting. Black and white can feel cold for warm or playful brands. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/mono-collage
```

Then open and look at every image in `styles/mono-collage/reference/` and pull a few frames from `styles/mono-collage/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Images | **OpenArt** (or a similar image generator), with the reference stills attached when the style has them | Required. This style is made from generated photo cut-outs, so without an image tool it cannot be made |
| Moving clips | **OpenArt** image-to-video, for the two or three shots where a figure walks, falls or turns | Claude moves the cut-out in code: slide, scale, tilt and a soft shadow that follows it |
| Sound effects | The set in `sounds/`: whoosh, tick, swoosh, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Montserrat font | Free |

Claude, an image tool and the free tools are required. The other paid tools make it look and sound better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** social short, explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | None. Every picture is generated | Logo for the wordmark (PNG or SVG, transparent background) |
| Explainer | None | Logo |
| Thought leadership | None | Logo; the link to the post the video is drawn from |

**General vibe (no screenshots):** every type here already needs no screenshots. This style never shows product screens.

**Does not make:** promo, product demo or testimonial. This style never shows real product screens, product photos or clear faces, so it cannot show the product or the customer. Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, type, motion and pace for yourself. `reference/frames/` and `reference/avoid/` come with the first real video made with this prompt.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (35 seconds, with its own voice, music and sounds) | Watch it first. Pull a frame every half second across two transitions to see the word reveals and the pace |
| `examples/keyframes/` | Six key frames from the inspiration video, one per scene, with words on | A quick look at the finished look across the video: the paper, the cut-out, the big word. Check every still and shot against them |
| `reference/inspiration/` | Eight frames from the inspiration video | The target for type, layout and the paper stage: the small line, the big word, the grid, the bullets, the accent pin |
| `reference/stills/` | Raw cut-out stills made with this file's image prompt, before any words | The target for every image you make: the black and white photo look, the soft shadow, the empty paper. Give two or three of them to the image tool as a style reference |

The video in `examples/preview.mp4` is the source of truth. The key frames in `examples/keyframes/` are supporting context: look at them whenever you make or judge a still or a shot, so the result matches the video's look as closely as possible. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another brand: never use its logo, brand name, words, footage, music or sounds in my video, and never use the reference images themselves. Do not reuse these subjects unless my script calls for them.

## Look

- **Frame.** The size I chose in stage 1. The style is made for vertical 9:16, 1080x1920. For 16:9 (1920x1080), keep everything the same and put the words on the left third with the subject on the right. For 4:5 (1080x1350), keep the 9:16 layout with the words in the top third and the subject a little smaller below. Type sizes below are for a short side of 1080 px.
- **Stage.** Warm off-white paper, `#F9F7F1`, with a soft grey vignette that darkens the corners to about `#76756F`. A very faint dashed grid (1 px, `#000000` at 6 to 8 percent, cells about 90 px) sits behind the words only, not across the whole frame. Very faint paper grain.
- **One subject per shot.** A black and white photograph, cut out cleanly and placed on the paper with a soft, low contact shadow. High contrast, deep blacks, no colour at all. The subject sits in the lower half to two thirds of the frame, and the words sit above it.
- **Surreal twist.** Each subject is an everyday photo with one thing wrong that carries the idea: a person in a suit with an old CRT monitor for a head, a marble bust floating on a cloud, one chess queen far bigger than the board, a fleet of paper boats with one big one in front, a meeting table seen from straight above, giant eyeballs peeking in from the edge, a figure falling upside down as a solid black silhouette.
- **People.** Never a clear real face. Show people from behind, as silhouettes, with an object for a head, as hands only, or as classical statues.
- **One accent.** One small object per video may carry a single colour (a blue pushpin, `#2F5BD3`, in the example). If I said yes to a site's brand, its main colour replaces that blue, and only that one object uses it. Everything else is greyscale.
- **Corner ornament.** A blurred chrome four-pointed star, cropped by the top-left and bottom-right corners, out of focus, drifting very slowly. It frames the shot; it never competes with the subject.
- **Wordmark.** The brand name or logo, small and black, centred at the top, throughout.
- **End card.** The only dark frame: `#0A0A0A`, wordmark centred in white, one line under it, the web address small at the bottom.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Montserrat. Free to download.
- **Stack:** a small line (Montserrat Medium, about 34 px at 1080 wide) sits directly above one big word or short phrase (Montserrat Bold, about 96 to 110 px, tight letter spacing). An optional third line under it, Montserrat Regular, about 30 px, in grey `#8A8984`.
- **Colour:** ink `#111111`. The third line and words that are leaving go grey.
- **Few words at once.** One big word (two or three only if short). Never a paragraph. The big word is the key word of the spoken line.
- **Position:** centred, or left-aligned with the left edge about 13 percent in, in the upper middle of the frame (the top of the stack at about 30 to 35 percent down).
- **Lists:** up to three lines, each with a small dark four-pointed star bullet, Montserrat SemiBold about 46 px, left-aligned, stacked with even gaps.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Montserrat Bold for the big word only.

## Motion and pacing

- **Fast.** A new subject every 2.5 to 4 seconds. The words change every 1 to 1.5 seconds, word by word with the voice.
- **Word reveals:** each word arrives out of a heavy blur (about 18 px to 0) with a fade and a small rise of about 12 px, in 0.3 seconds, eased out. Words leave by blurring out and fading to grey, or by blurring sideways as the next line arrives. Big words may come in letter by letter, 0.03 seconds apart.
- **Subjects:** enter with a short eased slide or scale (from 92 percent size), or rise from below with their shadow, then keep a slow push of 3 to 5 percent for the rest of the shot. Nothing is ever frozen.
- **Transitions:** mostly straight cuts on the beat, timed to a word. Once or twice per video, a fast spin-blur: the outgoing subject rotates about 20 degrees with heavy motion blur and is gone in 0.25 seconds. Sometimes the words stay while the subject changes under them.
- **Focus pulls:** a subject can blur out behind a new line of words to push attention to the text, then sharpen again.
- **Close:** cut to the dark end card, the wordmark builds in letter by letter, holds about 2.5 seconds, then fades to black.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, conversational library voice and tell me which. Direct it as a sharp, confident person making a point to one friend. Get word-level timings with it.
- **Music:** one calm atmospheric piano and ambient bed with no vocals. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 17 LU under the voice, ducked further whenever the voice speaks, with a fade in and out.
- **Sound effects:** this style uses more effects than most, because the words land on them. Use the set in `sounds/` (`whoosh.ogg`, `tick.ogg`, `swoosh.ogg`, `hit.ogg`), the same ones as the example video:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Whoosh | Each new big word or line as it blurs in, about one every 1 to 2 seconds | "A soft airy whoosh, short, breathy and smooth, no tone, about half a second" |
  | Tick | A list bullet or the accent object landing | "A tiny dry paper tick, very short and soft, no ring" |
  | Swoosh | The fast spin-blur transition | "A quick sharp swish of air, very short, like a fast hand movement" |
  | Hit | The cut to the end card, and at most one big turn in the script | "A deep muffled boom, distant and round, no crackle, fading over two seconds" |

  Put each effect's loudest point exactly on the frame where the word or cut lands. Skip the whoosh when two words land less than half a second apart.
- **Mix:** voice normalised to about -15 LUFS. Whoosh about 20 dB under the voice, tick about 18 dB under, swoosh about 13 dB under, hit about 9 dB under. Then the full mix to -15 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length, at about 150 words a minute, in short punchy lines of 3 to 8 words. Open on a claim or a contrast the viewer recognises. Keep every fact in the source. Mark the one key word of each line in bold: that word becomes the big word on screen. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 2.5 to 4 seconds. For each one write: the voice line, the subject and its surreal twist, the on-screen stack (small line, big word, third line), the motion, and which sound lands where. Choose one accent object for the whole video. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. With paid tools, each shot needs one image, and only the two or three shots with a moving figure need an image-to-video clip. Look up the current credit cost, tell me the total, and offer the free route if it is high.
4. **Stills.** Generate one image per shot, in the video's shape. Attach two or three images from `reference/stills/` to every generation as a style reference. Use this prompt, changing only the subject line:

   > Black and white photograph, high contrast, deep blacks, [9:16, 16:9 or 4:5]. [THE SUBJECT AND ITS SURREAL TWIST], cut out and placed on plain warm off-white paper, with a soft low contact shadow. The subject fills the lower two thirds; the top third is empty paper. Surreal editorial photo collage, clean edges, studio light. No colour, no text, no letters, no logos, no visible faces.

   Check every still against "Look" (and `reference/stills/`). Regenerate any that has colour (except the one accent object), a busy background, a clear face, text, or a painted or 3D-rendered look.
5. **Sheet.** Put the stills on one sheet, numbered, with the on-screen words and the voice line under each. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out from the timings when each shot starts and each word lands.
7. **Cut-outs.** Cut each subject off its background (keep the alpha channel) so the code can draw the shadow, the slide and the spin-blur. If a clip was made for a moving figure, cut that out frame by frame or keep it on its own paper background.
8. **Frames.** Write a script that builds every frame at 30 fps: paper, vignette, grain, the corner stars, the grid behind the words, the subject with its shadow and motion, the word reveals timed to the word timings, the wordmark, and the end card.
9. **Check frames.** Before the full render, render single frames at the busiest moments and check them against "On-screen type" (and `reference/inspiration/`). Fix any text that is cut off, overlaps the subject, or is a different size, weight or position from what this file says.
10. **Sound.** Place the effects from `sounds/` on the word and cut times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one subject, one idea and one big word per shot.
- Do give every subject one surreal twist that carries the line.
- Do land a whoosh on every new big word, and keep the music low.
- Do set every word in code, and keep everything greyscale except the one accent object.
- Do check your stills and frames against "Look" (and `reference/`) before you show me anything.
- Don't copy the reference content. Copy the look.
- Don't show a clear real face, a real logo or a real product screen.
- Don't use colour photos, 3D renders, illustrations or busy backgrounds.
- Don't put more than one big word or three list lines on screen at once.
- Don't hold a shot longer than about 4 seconds, and don't let anything sit frozen.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and "On-screen type" (and look like the same series as `reference/inspiration/`, without its brand).
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- The only colour in the video is the one accent object (and the end card is the only dark frame).
- No shot holds a still frame; something moves in every shot.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- No real logo, clear face or product screen appears.
- The final file plays from start to end with sound.
