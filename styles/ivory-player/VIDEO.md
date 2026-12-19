# Ivory Player video style

A warm, editorial launch film that lives inside a video player. On an ivory page, a rounded player frame with a file name above it and a segmented scrub bar below holds everything: a presenter talking to camera, a mauve title card in an elegant serif, a live dashboard, an animated 3D map. Small pastel side cards, comment pop-ups and a cursor play around the frame, and the camera dives in and out of it. It suits launching a creative, data or AI product made by people who care about craft.

> **Credit.** This style is inspired by [Introducing Claude Dashboards and Claude Motion](https://www.youtube.com/watch?v=en0GuyhieQk) by Claude. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Launches and promos for creative, data, analytics or AI products, product demos with a presenter, explainers that mix a person, data and animation, 45 to 90 seconds. |
| **Not good for** | Loud, fast social hooks, products with no visuals worth showing, and very corporate or very playful brands. |
| **Best audience** | Founders, designers, data and product teams, and AI-curious professionals. A calm, crafted, magazine-like taste. |
| **Pros** | Feels personal and premium at once: a real face, real product, and a frame that ties them together. The player frame makes any mix of footage look like one piece. Mostly built in code. |
| **Cons** | Needs a presenter (you on camera, or a HeyGen avatar, which costs credits) and real product footage. The 3D map or animation moments need Blender or an image-to-video tool for the best result. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/ivory-player
```

Then open and look at every image in `styles/ivory-player/reference/` and pull a few frames from `styles/ivory-player/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Presenter | **Your own talking-head recording** (best), or **HeyGen** Avatar 6 at 1080p of you | Required for promo and testimonial: a recording of yourself is free |
| Product screens | **Your own screen recordings** (light mode) | Required for promo and product demo; explainer uses generic charts drawn in code |
| Animated scenes (a 3D map, a model city) | **Blender**, for an exact low camera move over a simple 3D scene | A 2.5D tilt of a flat map drawn in code; less depth |
| The player, side cards, title cards, charts, every word | **Code: Python with Pillow and NumPy**, starting from `kit/player.py` | Required, free |
| Sound effects | The set in `sounds/`: click, paper, whoosh, pop. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, thought leadership, testimonial.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | A talking-head recording of the presenter (1080p, plain wall, eye level) or a HeyGen avatar; two to four light-mode screen recordings of the product, 1920x1080; a logo | Real numbers and labels for side cards; any animation or 3D render |
| Product demo | A light-mode screen recording of the flow, 1920x1080, and a short talking-head intro | A logo |
| Explainer | A talking-head recording or avatar; nothing else: charts and title cards are drawn in code | Screenshots of my product |
| Thought leadership | A talking-head recording or avatar | Two or three charts' worth of real data |
| Testimonial | A recording of the customer talking (1080p) and their name, role and company | Their logo; one number that shows the result |

**General vibe (no screenshots):** explainer and thought leadership need no screenshots: the player holds the presenter, serif title cards and simple charts drawn in code from made-up or supplied numbers.

**Presenter:** Face share choices: about 10%, about 20% (recommended: start, middle and end), about 30%, or the whole video. With your own recording the face is free; with HeyGen Avatar 6 at 1080p it is the most expensive part of the video (give the rough credit cost of each choice). The face always plays inside the player frame, never full screen, with side cards and comments around it. This style performs best with your screen recordings; tell the person this in stage 1.

**Does not make:** social short under 20 seconds (the frame and its slow dives need time). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (82 seconds, 16:9, 720p, with its own voice, music and sound) | Watch it first: how the player frame holds every kind of footage is the style |
| `examples/keyframes/` | Six key frames: a 3D map with time labels, the presenter with side cards, the mauve title card with chart cards, a dashboard, an italic caption on a path, a sentence being edited | Check every still and shot you make against them |
| `reference/inspiration/` | Eighteen frames across the whole video | The target for the ivory, the player frame, the pastels and the map |
| `reference/frames/` | Five frames with words: side cards, the serif title card, a comment pop-up, a comment thread, the closing line | The target for the serif and mono type |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another company: never use its logo, wordmark, product name, words, screens, footage, faces, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: the player at about 62 percent of the width, slightly right of centre, side cards in the left margin. For 9:16 (1080x1920), the player fills about 90 percent of the width in the upper half and side cards stack below it. For 4:5 (1080x1350), the player at about 88 percent of the width with cards below. Sizes below are for 1920x1080.
- **Page.** Warm ivory `#F4F3EE`, flat, no texture. Cards and panels in paper white `#FBFAF6`.
- **The player.** A rounded card (about 16 px corners) with the file name in small grey mono above (`#8B877F`) and a pill-shaped control bar below: play and loop icons, a scrub track split into chapter segments, a coral playhead `#D97757`, small icons on the right. Everything happens inside it.
- **Pastels.** Dusty mauve `#D4BFCC`, sage `#B7CDBF` and peach `#EDC9B2` for title cards and side cards; coral for the playhead, one accent per scene and the closing mark; deep ink `#1F1E1C` for words.
- **Side cards.** Small cards (about 230x150) with a tiny uppercase label and one big serif value (a name, a team, a number), springing in beside the player. Comment pop-ups: white cards with an avatar, a name and one line.
- **Data and animation.** Dashboards in a clean light UI; bubble charts in mustard `#E3A72F` and teal `#2B8C7E`; a low 3D map of a pale city with teal route lines and white label chips.
- **End.** The caption line in serif is selected like text, a second sentence types on, then my mark and wordmark in ink on ivory.
- **Words are never drawn by the image model.** Every word is set in code.

### On-screen type (set in code)

- **Fonts:** an elegant serif for titles, side-card values and captions (Fraunces or Source Serif 4, free; Liberation Serif as a fallback), Regular, sometimes italic; a mono for the file name (JetBrains Mono or DejaVu Sans Mono); Inter for UI and comments.
- **Sizes (1920x1080):** title card 60 to 72 px serif, left-aligned at the bottom left of the card; side-card values about 54 px serif; file name about 22 px mono; captions about 40 px serif italic; comments about 22 px Inter.
- **Editing beats:** a sentence on the page is selected with a blue highlight and a small text toolbar, then new words type after it.

## Motion and pacing

- **The camera dives.** It moves into the player until its picture fills the frame, and back out to show the frame and cards again. Every move is a smooth 0.8 to 1.2 second push or pull; a scene lasts 3 to 6 seconds.
- **The playhead runs** in step with the footage, and the cursor scrubs it at times; chapter segments change colour as they pass.
- **Cards spring in** (0 to 105 to 100 percent in about 0.3 seconds), one after another, and slide out when the scene ends.
- **Animated scenes** (the map, charts) move slowly and continuously: a low camera glide, bubbles drifting into clusters, a line drawing along a path with italic words riding it.
- **Close:** a cursor drags a few app icons around an Export button, then the caption edit and the end mark, about 8 seconds.
- **How the inspiration is timed** (82 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 3 s | A low glide over a 3D city map, time labels counting |
  | 3 to 6 s | Pull back: it is a video in the player, scrubbed by the cursor |
  | 6 to 10 s | The presenter talks; name, team and number cards spring in |
  | 10 to 14 s | The mauve title card with three small chart cards |
  | 14 to 23 s | The presenter again; comment pop-ups appear beside him |
  | 24 to 27 s | A row of tool logos; a line links them |
  | 27 to 41 s | A light dashboard builds and is explored, a prompt is typed |
  | 42 to 47 s | Bubbles drift into a map; an italic caption rides a path |
  | 47 to 61 s | The 3D map animates; comments ask for changes |
  | 62 to 72 s | Comments, the map in the player, Export with app icons |
  | 73 to 82 s | The caption is edited; the end mark |


## Sound

I could not listen to the inspiration's audio and could not transcribe it. What is below comes from its loudness peaks matched to the frames.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. Direct it as relaxed, curious and personal, like a maker showing a friend. If the presenter is on camera, their own voice is the voice-over; use Bill only for parts with no presenter.
- **Music:** one warm, laid-back bed with soft keys and a light groove, no vocals. Use `sounds/music.ogg` (3 min 20 s) unless I ask for a new one. About 18 LU under the voice.
- **Sound effects:** sparse and tactile: on clicks, cards springing in, pages turning between scenes, about one every 1 to 3 seconds. Use the set in `sounds/` (`click.ogg`, `paper.ogg`, `whoosh.ogg`, `pop.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Click | The cursor clicking or scrubbing | "A small soft switch click" |
  | Paper | A title card or caption appearing, a page turning | "A light paper page flip, short" |
  | Whoosh | A dive into or out of the player | "A soft quick swish" |
  | Pop | A side card or comment springing in | "A short soft pop, warm" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Click about 22 dB under the voice, paper about 22 dB under, whoosh about 20 dB under, pop about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script at about 150 words a minute: a one-line hook on an animated scene, the presenter's introduction (who and what), two to four parts each with its footage (product, chart, animation), and a close. Mark which lines the presenter says on camera. Keep every fact in the source. Show it to me as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Scenes of 3 to 6 seconds: the line, what plays in the player, the side cards or comments, whether the camera dives in or pulls out, the playhead position, and the sound. Save it as `storyboard.md`.
3. **Cost check.** Your own recording is free; with HeyGen, give the credit cost for the face share I chose. Blender renders are free. Tell me the total.
4. **Sheet.** Build one frame per scene with `kit/player.py` (`player()`, `side_card()`, `title_card()`), on one sheet, numbered, with the line under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Voice and face.** Use my recording, or generate the HeyGen clip and the Bill voice-over for the rest, with word timings.
6. **Frames.** Render at 30 fps: every piece of footage inside `player()`, the playhead moving in step, side cards and comments springing in, dives as smooth scale moves with sub-pixel `place()`. Render map moves in Blender or as a 2.5D tilt.
7. **Check frames.** Compare with `examples/keyframes/` and `reference/`. Fix any footage shown full screen without the frame for long, cards that overlap the face, serif text too thin to read, and colours outside the palette.
8. **Sound.** Place the effects, add the music, and mix.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep everything inside the player frame, and dive in and out of it.
- Do keep the page ivory and the pastels soft.
- Do use the serif for titles and values, and keep cards to one value each.
- Do keep the presenter inside the frame, with cards around them.
- Don't use dark backgrounds, saturated colours or heavy shadows.
- Don't cut hard between scenes; dive or pull.
- Don't copy the inspiration's mark, names, footage or wording. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names or screens.
- The player frame and playhead are in nearly every scene, and the playhead moves smoothly.
- Every side card has one label and one value.
- The presenter's face is never covered by a card.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
