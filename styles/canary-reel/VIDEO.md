# Canary Reel video style

A presenter talks to camera, and tall, narrow, canary yellow serif words land on the picture in the frame they are said. One giant word slips behind the head. Prints with a thin white edge are pinned beside the face, short lists stack up, and the crop jumps in with each new idea. Near the start, the picture burns out like old film into a title over film shots with round corners on black.

## At a glance

| | |
|---|---|
| **Good for** | Opinion pieces, lessons and explainers with one speaker, 5 to 20 minutes, on business, marketing, design or culture. |
| **Not good for** | Software demos, videos full of charts and videos with no speaker. |
| **Best audience** | Founders, marketers and creators watching on YouTube. |
| **Pros** | Bold and quick to make: most of it is your own footage plus words. Works in almost any room. |
| **Cons** | Needs a speaker on camera (your own footage or an AI avatar), and a script that breaks into short, strong phrases. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/canary-reel
```

Then open and look at every image in `styles/canary-reel/examples/keyframes/` and pull a few frames from `styles/canary-reel/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/canary-reel/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write the yellow words, print or list that lands on it. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the words and prints timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code; Opus 5.6 if it builds the film shots in Blender) | Required |
| The presenter | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam |
| Words, prints, doodle and film burn | HTML canvas filmed in Chrome, starting from `kit/cr.js` | Required, free |
| Cutting the presenter out for the word behind the head | Robust Video Matting with ONNX Runtime (`kit/matte.py`) | Required, free |
| Old-film shots | Your own clips, or **Blender** (`kit/hall.py` is a small theatre made in code) | A slow move across a photo |
| Voice | The voice in the presenter footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg and the Abril Fatface font | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic or script, and presenter footage (1920x1080 or larger, or an AI avatar) | 3 to 10 pictures or screenshots for the prints (1000 px high or more), 2 or 3 short clips for the film shots, a logo |
| Thought leadership | The idea in one sentence, two or three examples, and presenter footage as above | The same |

**General vibe:** use simple objects and made-up posters for the prints. Never show made-up figures as if they were real ones about my product.

**Does not make:** product demo, promo, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up helper called "Rowsby" that fills seats at small events. The presenter is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (22 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the words, pictures and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 22 seconds, so it is busier than a real video.

Copy the look, not the content: use my words and pictures, not our theatre, scarf, soup poster and crown.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, put prints and lists above the head and titles over the chest.
- **Presenter.** Full frame, exactly as filmed: no colour change, no dark corners. Three crops: 100%, 124% and 145 to 160%. Hard cuts between them.
- **Yellow** `#FFDB05` is the only text colour. A soft dark shadow, never a box.
- **Prints.** Thin white edge, soft shadow, about 65% of the frame high, straight or tilted up to 3 degrees.
- **Old film.** Round corners on black, grain, a little dust, a slow camera move.

### On-screen type (set in code)

- **Giant word behind the head:** Abril Fatface, 70% wide, about 560 px. One short word, runs across two thirds of the frame.
- **Film title:** Abril Fatface, 70% wide, about 430 px, then 210 px. Two lines, one giant and one about half its size.
- **Title over the chest:** Abril Fatface, 70% wide, about 205 to 235 px. Two to five words, low in the frame.
- **Second line:** Abril Fatface, 70% wide, about 105 px. Tucked close under the title.
- **List lines:** Abril Fatface, 70% wide, about 140 px. Stacked in the empty side of the frame.

## Shot types

1. **The word behind the head.** A giant word sits between the speaker and the wall. The next words go in front, over the chest.
2. **The list beside the face.** The speaker moves to one side of a tighter frame. The lines stack up in the space.
3. **Pinned prints.** Photos, posters and screens as small prints with a thin white edge, next to the face.
4. **The old-film title.** A film shot with round corners on black, with the title across it.
5. **The punch-in title.** A tighter crop arrives together with the words.
6. **The neon doodle.** One glowing drawing that follows the head and acts out the title.

## Motion and pacing

Things pop on in a single frame, on the word, and then stay perfectly still. The one exception is a print of a live screen, where the numbers can change.

- **The word behind the head.** Pop: The giant word appears in one frame, as it is said. Layer: The head and the raised hand stay in front of it. A cut-out of the speaker is laid over the word. Second line: The rest of the sentence pops on over the chest about 0.9 s later. Hold: Both stay still for about a second, then leave with the next cut.
- **Punch in on the words.** Cut: A hard cut to a tighter crop, with no zoom you can see. Title: The words arrive in the same frame as the cut. Second step: Ours goes in twice: 100%, 124%, then 150%. Small line: A smaller second line lands with the last cut.
- **Prints pinned beside the face.** Reframe: Cut to a tighter crop with the face on the right. Print: A picture with a thin white edge and a soft shadow pops on, already in place. Swap: Usually one print replaces the last. Ours drops each new one on a loose pile. Pace: Ours lands one a second. In a real video hold a picture for 1 to 3 s, and a screen you explain for longer.
- **The list that builds.** Reframe: The face moves to one side, the other side is left empty. Lines: One line at a time, each on its word. Ours are about 0.5 s apart. Keep: Earlier lines stay, so the full list is there at the end. Leave: The whole list goes at once with the next cut.
- **Film burn into the title.** Burn: About 0.4 s in all: a near-white flash, then scratches and a red glow that clears. Ours starts with a small red leak. Film: Short shots, about one second each, with round corners on black, grain and dust. Title: The first line pops on during one shot, the second line about a second later. Both hold through the cuts. Back: A second burn brings the speaker back.
- **A doodle that follows the head.** Pop: A neon drawing appears with the title, in one frame. Follow: It is tied to the head and moves with it. Tuck: The back of ours goes behind the hair, so it looks worn. Rarely: Use it once per video, for one joke.
- **Pacing:** the picture changes about every 2.7 seconds: a new crop, a title, a print or a list line.

## Sound

- **Voice:** leads everything. Each word or print lands in the frame its word is said.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the presenter says, and what lands on screen. Mark the film title (two short lines), one or two giant words, the titles (two to five words), the lists and the prints. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types and a crop. Never use the same crop twice in a row.
3. **Cost check.** The words and prints spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit, with a real frame of the presenter.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Presenter and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Cut-out.** Run `kit/matte.py` on the shots with a giant word or a doodle only.
8. **Build** each move from `kit/cr.js`, each word on its spoken word.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the eyes or mouth, no clipped words.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pop every word on in one frame, exactly as it is said.
- Do use two to five words per title. Never subtitle the whole talk.
- Do change the crop with every new idea: full, a bit closer, then close.
- Do leave the side of the frame empty before a print or list goes there.
- Do save the giant word behind the head for one or two chapter starts.
- Do wear plain clothes in front of a background that isn't yellow.
- Don't slide, fade, bounce or shake the words.
- Don't put a box, bar or outline behind the yellow.
- Don't cover the eyes or mouth with a word or a print.
- Don't add a second text colour.
- Don't use the film burn between every shot. Keep it for the opening title and a few inserts.
- Don't grade or filter the speaker footage. Use it as filmed.
- Don't copy the example's words, pictures or name. Copy the look.

## Style values

```yaml
style: Canary Reel
format: 16:9, 24 or 25 fps
colour:
  words: "#FFDB05"          # the only text colour
  print-edge: "#FFFDF6"
  film-surround: "#000000"
type:
  font: Abril Fatface       # free, Google Fonts
  width: 70%                # squeeze sideways only
  thicken: stroke 1.8% of the size, same yellow
  shadow: { colour: "rgba(30,14,0,.62)", blur: 10% of size, down: 2% of size }
  behind-head: { size: 560px at 1080p, one word }
  film-title: { size: 430px then 210px at 1080p }
  chest-title: { size: 205-235px at 1080p, baseline at about 85% of the height }
  second-line: { size: 104px at 1080p }
  list: { size: 138px at 1080p, lines 166px apart }
speaker: { as filmed, crops: [100%, 124%, 145-160%], hard cuts only }
prints: { height: 65% of the frame, edge: 9px, soft shadow, tilt: 0-3 degrees }
film: { round corners: 54px, black margin: 3-4%, grain, dust, slow camera move }
moves:
  word: { pops on in 1 frame, on the spoken word, never moves }
  behind-head: { second line about 0.9s later }
  punch-in: { hard cut, words land in the same frame }
  prints: { 1-3s each, longer for a screen you explain }
  list: { one line per spoken item }
  film-burn: { 0.4s at 25 fps: red leak 1 frame, white 3, sepia 1, red leak and scratches 2, glow clears 3 }
  doodle: { follows the head, once per video }
pacing: { picture change: about every 2.7s, first title within 2s }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/canary-reel/) again and compare: every move in your video matches its clip there.
- No word or print covers the eyes or mouth.
- Every word lands on its spoken word, in one frame, and then stays still.
- The giant word can still be read with the head in front of it.
- Yellow is the only text colour.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
