# Doodle Mascot video style

A friendly, witty product film led by a cast of ink-drawn mascots. Simple black line faces in white circles, each with one prop (a cowboy hat, a hard hat, a headset), pop up on a warm off-white page beside short black headlines. Between them the camera drops into the product, framed by a cobalt-blue border, where a prompt is typed and a table fills itself in; once in a while a single word types huge across the whole screen. It suits launching AI agents, assistants or any product with a personality.

> **Credit.** This style is inspired by [Introducing Notion 3.0: Agents](https://www.youtube.com/watch?v=R1cF4T4lgI4) by Notion. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Launches and promos for AI agents, assistants, bots and automation; product demos of a chat or prompt flow; explainers with a light touch; social shorts. 30 to 90 seconds. |
| **Not good for** | Serious, technical or regulated brands that can't be playful, testimonials, and products with no interface to show. |
| **Best audience** | Knowledge workers, startup and product teams, and anyone curious about AI tools. A clean, witty, editorial taste. |
| **Pros** | The mascots give the product a personality and a running joke. Clean and readable on any screen. Nearly everything is drawn in code; only the product needs real recordings. |
| **Cons** | Mascot drawings need care to stay simple and consistent; an image tool helps for more detailed props. Promo needs clean light-mode recordings. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/doodle-mascot
```

Then open and look at every image in `styles/doodle-mascot/reference/` and pull a few frames from `styles/doodle-mascot/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Mascots and props | **Code** for the faces (one-line drawings stay identical in every shot, `kit/doodle.py`); **OpenArt** for any detailed prop drawing in the same black ink line style | Faces are always in code; props drawn in code as simpler shapes |
| Product screens | **Your own screen recordings**, light mode, inside the cobalt frame | Required for promo and product demo; explainer uses generic chat and table screens built in code |
| Every word, the frame, carousels and the giant typed word | **Code: Python with Pillow**, starting from `kit/doodle.py` | Required, free |
| Sound effects | The set in `sounds/`: key, pop, done, whoosh. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Light-mode screen recordings of the product (two to four flows, 1920x1080 or larger), and a logo | The names of the agents or features, one per mascot |
| Product demo | A light-mode screen recording of the whole flow, 1920x1080 or larger, typed slowly, and a logo | The exact prompts to type |
| Explainer | None: mascots, headlines and generic chat and table screens drawn in code | A logo; screenshots of my product |
| Social short | None in the general vibe | A logo |

**General vibe (no screenshots):** explainer and social short need no screenshots: a generic prompt box, a chat reply and a simple table are drawn in code with made-up rows, framed in cobalt like the real product would be.

**Does not make:** thought leadership (the mascots make it light, not authoritative) or testimonial (no real faces). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (90 seconds, 16:9, 720p, with its own music and sound) | Watch it first: the rhythm of mascot, product, giant word is the style |
| `examples/keyframes/` | Six key frames: mascots over a headline, a carousel of props with a selection, a mascot with a speech bubble, a giant typed word, a mascot thinking, a grid of agent cards | Check every still and shot you make against them |
| `reference/inspiration/` | Nineteen frames across the whole video | The target for the line drawings, the cobalt frame and the page |
| `reference/frames/` | Five frames with words: a two-line headline, a speech bubble, a prompt box, a waveform and transcript, a closing line | The target for headline weight, size and the prompt box |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, words, screens, footage, faces, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: a mascot centred above a one- or two-line headline; product shots inside a cobalt frame that fills the screen edge to edge with a 40 to 60 px border showing. For 9:16 (1080x1920), the mascot at about 30 percent height, the headline under it, product shots cropped to the part being used. For 4:5 (1080x1350), as 16:9 with the headline wrapped to two lines. Sizes below are for 1920x1080.
- **Page.** Warm off-white `#F8F8F6`, flat. Words in near-black `#111111`.
- **Mascots.** A white circle with a thick black outline and a face of a few strokes: two short brows, a hooked nose, a dot or short mouth. Each mascot has one prop that defines it (a cowboy hat, a hard hat, a headset, a flower, a pencil). Props are flat, outlined, with at most one soft fill colour (tan `#B08968`, yellow, red `#E5483B`, blue). Mascots appear alone, in a group of five, or in a grid of named cards.
- **Product.** Light-mode screens framed by a cobalt blue `#2383E2` border, the page white with grey text and one blue send button; selection outlines in `#3B82F6`.
- **Giant word.** Once or twice, one word types across the whole screen at about 260 px, black on the page, with a thick black caret, so big the end runs off the edge.
- **Colour count.** Off-white, black, cobalt, and the props' soft colours. If I said yes to a site's brand, its main colour replaces the cobalt.
- **End.** The mascot group returns over the closing line; then my URL in black; then my logo and wordmark.

### On-screen type (set in code)

- **Font:** Inter SemiBold for headlines (Inter Display or any neutral grotesk; if I said yes to a site's brand and its font is free, use that), near-black, centred.
- **Sizes (1920x1080):** headlines about 72 px, one or two lines, at most eight words; speech bubbles about 32 px Medium in a white rounded bubble with a soft shadow; the giant word about 260 px.
- **Typing:** prompts type into the box at about 25 characters a second; the giant word at about 8 letters a second with the caret blinking.

## Motion and pacing

- **Three beats repeat:** a mascot moment on the page (2 to 4 s), a product moment in the cobalt frame (3 to 8 s), and now and then a giant word (2 s). Hard cuts between beats; inside a beat the camera drifts or pushes in gently.
- **Mascots pop** in with a spring (0 to 110 to 100 percent, 0.3 s) and blink or turn their head. A group arrives one by one, left to right.
- **Carousels:** a row of prop tiles slides one step at a time and a blue selection box lands on the chosen one, which grows a little; the chosen prop jumps onto the mascot.
- **In the product,** a cursor clicks, a prompt types, a "Thinking" line with three coloured dots appears beside the mascot, then rows fill in a table one by one and status pills change colour.
- **Close:** about 8 seconds: a grid of named mascot cards scrolls past, the group over the closing line, the URL, the logo.
- **How the inspiration is timed** (90 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 1 s | The logo, a cursor |
  | 1 to 4 s | One mascot, then five, over a two-line headline |
  | 4 to 9 s | Into the product in the cobalt frame: a page, a to-do list, the assistant opens |
  | 10 to 19 s | A prop carousel picks a hat; a name and role are filled in |
  | 20 to 22 s | The mascot says hello in a speech bubble |
  | 23 to 24 s | A giant word types across the screen |
  | 25 to 33 s | A prompt types; "Thinking" with coloured dots |
  | 34 to 60 s | The product works: searches, a table fills, a summary page |
  | 60 to 75 s | A meeting is transcribed (waveform), the table updates; "all complete" |
  | 75 to 82 s | Named mascot cards, then a grid of many |
  | 82 to 90 s | The group over the closing line, the URL, the logo |


## Sound

I could not listen to the inspiration's audio and could not transcribe it. What is below comes from its loudness peaks matched to the frames.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. Direct it as dry, warm and a little funny. Short lines, pauses for the jokes. This style also works with no voice, carried by the headlines and music.
- **Music:** one sunny, light, upbeat bed with a relaxed groove, no vocals. Use `sounds/music.ogg` (64 seconds, loop it for longer videos) unless I ask for a new one. About 14 LU under the voice.
- **Sound effects:** light and regular: typing, mascots popping, tasks completing, on the beat about once a second. Use the set in `sounds/` (`key.ogg`, `pop.ogg`, `done.ogg`, `whoosh.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Key | Each letter of a typed prompt or giant word (play it per letter, with small volume changes) | "A single soft keyboard key press, short" |
  | Pop | A mascot or speech bubble springing in, a prop tile selected | "A short round soft pop" |
  | Done | A task or row completing, "all complete" | "A short bright confirming click-chime" |
  | Whoosh | A carousel sliding, a cut into the product | "A quick light swish" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Key about 26 dB under the voice, pop about 20 dB under, done about 18 dB under, whoosh about 20 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script at about 140 words a minute: a two-line headline promise, the mascot introduced with its job, two to four product moments each with one prompt, one giant-word moment, and the close. Keep every fact in the source. Give each mascot one prop. Show it to me as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Beats of 2 to 8 seconds: the line, mascot or product or giant word, what is typed or clicked, the mascot's prop, and the sound. Save it as `storyboard.md`.
3. **Cost check.** Mascots are drawn in code (free). With OpenArt, each detailed prop is one image. Tell me the total.
4. **Mascots.** Draw each with `mascot()` in `kit/doodle.py` and keep the same stroke weight for every one. For a detailed prop, generate it with the prompt: "Simple black ink line drawing of [PROP], thick even outline, flat, one soft [COLOUR] fill, plain white background, no shading, no text", then cut it out.
5. **Sheet.** One frame per beat, numbered, with the line under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings, or time the beats to the music if there is no voice.
7. **Frames.** Render at 30 fps from `kit/doodle.py`: mascots, carousels and the giant word in code, my recordings inside the cobalt frame with gentle push-ins, typing in code over the recording where the real typing is too fast.
8. **Check frames.** Compare with `examples/keyframes/` and `reference/`. Fix any mascot whose lines changed weight, any headline over eight words, and any product text too small to read.
9. **Sound.** Place keys per letter, pops, dones and whooshes, add the music, and mix.
10. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give every mascot the same stroke and one prop it always keeps.
- Do keep the page plain and the headlines short.
- Do frame every product shot in the cobalt border.
- Do use the giant typed word once or twice, not more.
- Don't shade, texture or colour in the faces.
- Don't let lines wobble or redraw between frames.
- Don't copy the inspiration's mascots, props, logo or wording. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names or screens.
- Every mascot's face and stroke weight is identical in every shot it appears in.
- Every product shot sits inside the cobalt frame.
- The giant word runs off the edge and the caret is crisp.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
