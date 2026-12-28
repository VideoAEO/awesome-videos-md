# Walnut Library video style

A software film that feels like a quiet evening in a good library. A speaker talks in lamp light, big white serif words stand in the room behind the furniture, and calm warm-white product screens show the point. Hard cuts only, a still camera, and one burgundy accent that ties the room to the product.

## At a glance

| | |
|---|---|
| **Good for** | Product films for serious buyers: finance, legal, operations, security. One to two minutes, for a website or YouTube. |
| **Not good for** | Loud launch films, playful consumer apps and long tutorials. |
| **Best audience** | Buyers who want to feel they are in safe hands. |
| **Pros** | Looks expensive with one room and one speaker. The camera never moves, so each view of the room is a single render. |
| **Cons** | It needs a good script and a clear voice, and a real product screen to show. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/walnut-library
```

Then open and look at every image in `styles/walnut-library/examples/keyframes/` and pull a few frames from `styles/walnut-library/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/walnut-library/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 30%, or about 50%, which is recommended for this style because the speaker carries it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write what is on screen (speaker, words over the room, picture, icons, product screen or notice card). Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the words and screens timed to it, and soft music well under it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| The library | Blender, run from Python, starting from `kit/blender/room.py` | Required, free. Or film in a real wood-panelled room |
| Words, screens, icons and cards | HTML pages filmed in Chrome, starting from `kit/wl.js` | Required, free |
| The speaker (optional) | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone or webcam, or leave the face out: the room, words and screens carry it |
| Voice | The voice in the speaker footage. For an AI voice, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Newsreader and Instrument Sans | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** product demo, promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Product demo | Two to four screenshots of the product (1600 px wide or more), the one job it does, and a logo | Speaker footage (1920x1080 or larger), three pictures of the problem |
| Promo | One screenshot of the product (1600 px wide or more), one line on what it does, and a logo | The same as above |

**General vibe:** the example's product is made up. In a real video, redraw or show my own screens. Never invent features or numbers for my product.

**Does not make:** explainer, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up product called Ostrey. The speaker is a HeyGen digital twin. The library is a Blender scene.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (32 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The room, and the code for every move | Start from this code. Change the words, the product and the objects; keep the timing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video. It packs every move into 32 seconds, so it shows less of the speaker than a real video should.

Copy the look, not the content: use my story, my product and my words, not Ostrey's.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 25 frames a second. For 9:16, move the camera back and stack the words in three or four lines.
- **Two worlds.** People sit in near-black walnut with warm lamps. The product sits on warm white with black buttons and almost no colour.
- **Speaker.** In the room, or on a screen in a walnut frame on the library wall. Footage exactly as filmed: no colour change, no dark corners, no cut-out.
- **Words over the room.** One short sentence in white serif, two lines, standing behind the chair or lamp in front.
- **Product screens.** The whole page, never a tight crop. Pink marks only the rows that matter.
- **Colours.** Walnut dark `#1D0C08`: shadows and the far walls. Walnut `#5A2A1A`: lit wood panels. Burgundy `#6B1420`: velvet chair, app icon, chart bars. Lamp light `#F6E3BE`: shades and glowing panels. Brass `#B98A4A`: lamp stands, handles. Warm grey `#E9E7E2`: page behind icons and pictures. Screen white `#F5F3F0`: behind the product cards. Ink `#1A1715`: text and buttons. Quiet grey `#6D6862`: second-level text. Marker pink `#F6CFDD`: the rows or lines that matter. Dusty black `#232120`: behind the notice card.

### On-screen type (set in code)

- **Words over the room:** Newsreader Regular, 226 px. White, two lines, no shadow, tight spacing.
- **Name tag:** Newsreader Regular, 70 px. White, bottom left, job title below in sans.
- **Headline in the app:** Newsreader Regular, 92 px. Ink, a full sentence, grey line below.
- **App text:** Instrument Sans, 22 to 27 px. Ink or quiet grey.
- **Picture captions:** Newsreader Regular, 58 px. Ink, one short line.
- **Product name:** Newsreader Regular, 168 to 210 px. Ink on grey, or cream on burgundy at the end.
- **Notice card:** Newsreader, Instrument Sans, 76 and 33 px. Serif question, grey detail below.

## Shot types

1. **Speaker with a name tag.** In our version the speaker is on a screen in a walnut frame. In yours, the speaker can also sit in the room.
2. **Words over the room.** The wide room with one short sentence across it. The words pass behind the lamp and the chair.
3. **Black-and-white picture.** One still picture on warm grey, with a lot of empty space around it.
4. **Many into one.** Small icons joined by hairlines to a single name.
5. **Whole product screen.** The full app page, never a tight crop. A side panel answers a question.
6. **Notice card.** One question on a dusty near-black page, two buttons and a pointer. Our video then ends on the product name in cream on burgundy.

## Motion and pacing

- **A name tag rises, then a closer shot.** Tag: The name climbs out of its own baseline in about 0.45 s, fast then slow. Lines: Company and job title follow about 0.35 s later. Cut: A hard cut from the wide view to a closer one, no zoom. Frame: The walnut frame and the lamp are ours; the original speaker sits in the room.
- **The words light the lamps.** Words: One word or short pair at a time, on the beat of the voice, with no fade. Depth: The words stand behind whatever is in front: here the chair and the lamp. Lamps: In ours, each step also switches on a light, about 0.15 s each. Hold: The full line stays for about a second in the original and 2 s in ours, then a hard cut.
- **Three stills in two and a half seconds.** Rhythm: About 1 s, then 0.4 s, then just over 1 s. Look: Black and white on a warm grey page. Layout: In ours, each picture has its own shape and place. Caption: The short serif line beside each picture is ours too.
- **Four sources, one name.** Icon: Fades in over about 0.17 s. Line: A hairline draws in about 0.5 s, fast then slow. Next: The original starts a new icon about every 0.85 s; ours are about 0.45 s apart. Name: The lines join and the name rises from a mask.
- **Ask, and the page makes room.** Click: The panel arrives in about 0.2 s and the page narrows beside it. Answer: After a short wait the text streams in, about half a second in the original and 1 s in ours. Marker: In ours, the two rows the answer talks about turn pink, and so do their dots on the time line. Chart: A small chart lands under the answer; ours grows its bars.
- **One card, one decision.** Still: The card is there from the first frame, with nothing else moving. Pointer: Waits about a second, then moves to the button in about 0.5 s. Click: In the original this cuts to the app. Fold: In ours, the card folds down into one serif line with the result.
- **Cuts:** hard cuts only. The camera never moves.
- **End card:** about 2 seconds. The product name in cream on burgundy rises into place, and one short line fades in beside it.
- **Rhythm:** talk, show, talk, show. Open with about 11 seconds of the speaker in a one minute video. After that, no scene lasts longer than about 8 seconds.
- **Speaker:** on screen for about half of the video.

## Sound

- **Voice:** leads everything, with almost no pauses. Bring in each word, icon or answer as it is said.
- **Music:** soft, 15 to 18 dB under the voice. Let it rise a little on the logo.
- **Sound effects:** none.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the speaker says, and what is on screen. Pick one short sentence for the room, and one question the product answers. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The room, words and screens spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot. Render the room at low quality first (in `kit/`: `python blender/room.py wide draft 16 50 all`, then `python blender/light.py draft wide wide.png all=1` turns it into a picture you can open), and set my screens in the app page.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Room.** Render each camera view once at full quality, with each lamp as its own picture, then run `room_pictures.py`.
8. **Draw.** Build each scene from the closest one in `kit/wl.js`. Set each word, icon and answer to the moment it is said.
9. **Film** each scene with `cap.py`, then join them with ffmpeg and add the voice and music.
10. **Check** a frame every half second: nothing over the face, no word lost behind the furniture, every number adds up.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the room dark and let a few warm lamps do the lighting.
- Do use burgundy as the only accent, in the room and in the product, so the two worlds belong together.
- Do put one short sentence over the room, one word at a time.
- Do show the whole product page, so people can see where they are.
- Do mark only the rows or lines that matter in pink.
- Do come back to the speaker after every one or two screens.
- Don't zoom, pan or slide between scenes. Cut.
- Don't put big words across the speaker's face.
- Don't add bright brand colours to the room.
- Don't fill the screen with tiny text that nobody can read in five seconds.
- Don't use sound effects on clicks and cuts.
- Don't copy the example's story, product or numbers. Copy the look.

## Style values

```yaml
style: Walnut Library
format: 16:9
speaker: { in a dark wood room, or on a framed screen in it; footage as filmed }
room: { wood: "#5A2A1A" to "#1D0C08", accent: burgundy "#6B1420", light: warm lamps "#F6E3BE", camera: still }
pages: { icons-and-pictures: "#E9E7E2", app: "#F5F3F0", cards: "#FFFFFF", notice: "#232120" with dust }
ink: { text: "#1A1715", second: "#6D6862", marker: "#F6CFDD" }
type:
  big: Newsreader          # free, Google Fonts
  app: Instrument Sans     # free, Google Fonts
  words-over-room: { weight: 400, size: 226px at 1080p, two lines, white, spacing: -0.022em }
motion:
  cuts: hard cuts only, still camera
  name-tag: { rise from a mask 0.45s, next lines +0.35s }
  words: { one or two per beat of the voice, no fade, behind the front objects }
  lamps: { one per step, 0.15s (our idea) }
  icon: { fade 0.17s }
  hairline: { draw 0.5s, fast then slow, 2 to 3px }
  side-panel: { 0.2s, page narrows to make room }
  answer: { short wait, streams in 0.5 to 1s }
  pointer: { waits 1s, moves in 0.5s, small press on click }
  pictures: { 1.0s, 0.4s, 1.1s }
  end-card: { about 2s, cream name on burgundy, rises from a mask 0.45s, one line fades in at 0.7s (our version) }
pacing: { average shot: ~3s, longest screen: ~8s, speaker share: ~49% }
sound:
  voice: leads, almost no pauses
  music: soft, 15 to 18 dB under the voice (our advice)
  sfx: none
  master: { loudness: -14 LUFS, peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/walnut-library/) again and compare: every move in your video matches its clip there.
- Every word over the room can be read, even where it passes behind something.
- No word or card covers the face.
- The only strong colour is burgundy, plus pink on the rows that matter.
- The product screen shows my real product, and its numbers add up.
- The camera is still in every shot, and every change of scene is a hard cut.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
