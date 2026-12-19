# Corner Sweep video style

A face-to-camera YouTube tutorial with clean, bright overlays. The presenter talks from a dim, warm home studio; between takes the video cuts to white cards with a blue gradient sweeping up from the corner, holding the presenter in a rounded inset beside a short bulleted list with key words in blue, big numbered chapter cards, highlighted research snippets and the presenter's own screen inside a blue-edged frame with a small face bubble in the corner. The hook shows a struck-through old way and a "later in the video" teaser. It suits long-form how-to and opinion videos.

> **Credit.** This style is inspired by [The New Way of Cold Emailing in 2026](https://www.youtube.com/watch?v=h8u840Wm-BI) by Instantly. All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Long YouTube tutorials, how-tos, tool walk-throughs, thought leadership and opinion videos, 5 to 20 minutes, with numbered steps or chapters. |
| **Not good for** | Short promos, polished brand films, and products with no screen to share. It needs a person who talks well on camera. |
| **Best audience** | YouTube viewers who want to learn a skill: marketers, founders, freelancers, sales and creator audiences. |
| **Pros** | Builds trust through a real face, and the overlays make dense advice easy to follow. Cheap: one camera, screen recordings and code-drawn cards. Chapters make it easy to cut into shorts. |
| **Cons** | Needs a presenter on camera (or a HeyGen avatar, which costs a lot over a long video) and many screen recordings. Long videos are long edits. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/corner-sweep
```

Then open and look at every image in `styles/corner-sweep/reference/` and pull a few frames from `styles/corner-sweep/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Presenter | **Your own camera recording** (best: dim warm room, lamp and plant behind, eye level), or **HeyGen** Avatar 6 at 1080p | Required; recording yourself is free |
| Screen shares | **Your own screen recordings** at 1920x1080 or larger | Required for product demos and tutorials that show a tool; explainers can use the cards only |
| Cards, chapter numbers, highlights, the face inset and bubble, every word | **Code: Python with Pillow and NumPy**, starting from `kit/sweep.py` | Required, free |
| Sound effects | The set in `sounds/`: whoosh, thud, pop, click. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | The presenter's own voice from the recording; for avatar videos, **ElevenLabs** voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | Your own recording |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer (tutorial) | A face-to-camera recording of the whole script (1080p or 4K, eye level); one screen recording per step that shows a tool (1920x1080+) | Sources for any statistic (a URL or PDF per figure, to show as a highlighted snippet) |
| Thought leadership | A face-to-camera recording of the whole script | Sources for statistics; one or two screenshots |
| Product demo | A face-to-camera intro and outro, and a screen recording of every step (1920x1080+) | A logo |
| Social short | A 30 to 60 second vertical cut of the face recording (or the 16:9 one to crop) | One card's worth of bullet points |

**General vibe (no screenshots):** explainer and thought leadership can skip screenshots: the white sweep cards, chapter numbers and highlighted snippets carry the visuals between the presenter's takes.

**Presenter:** This style is presenter-led. Face share choices: about 30%, about 50%, or the whole video between overlays (the inspiration is face-to-camera for about half its length). With your own recording the face is free; with HeyGen Avatar 6 at 1080p, a long tutorial is expensive, so give the rough credit cost of each choice and recommend recording yourself. During screen shares the face stays as a small round-cornered bubble in the bottom-right corner. This style performs best with your screen recordings or screenshots; tell the person this in stage 1.

**Does not make:** promo or testimonial (it is a teaching format, not a brand film or a customer story). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from a 14-minute inspiration video. `examples/preview.mp4` is a 43 second reel cut from it: the first 20 seconds (the hook), then one short moment for each editing move. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | A 43 second reel from the inspiration video (16:9, 720p, with its own voice): the hook, a bullet card with the face inset, a highlighted research snippet, a screen share with the face bubble, a numbered chapter card, a chapter badge over a screen share | Watch it first: it shows every move the style uses |
| `examples/keyframes/` | Six key frames: the presenter in the studio, the struck-through old way, the "later in the video" teaser, a bullet card, a highlighted snippet, a numbered chapter card | Check every still and shot you make against them |
| `reference/inspiration/` | Eighteen frames across the full 14-minute video, named by their time in seconds | The target for the studio light, the sweep, the cards and the screen frame |
| `reference/frames/` | Three frames with words: a bullet card, a highlighted snippet, a chapter card | The target for bullet type, blue key words and highlights |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to another creator: never use its logo, wordmark, product name, words, screens, footage, faces, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080: the presenter centred, chest up; cards at about 70 percent of the width. For 9:16 (1080x1920) shorts, crop the presenter to the face and shoulders in the top half and put the card (stacked: face inset above, bullets below) in the bottom half. For 4:5 (1080x1350), crop the presenter tighter and use cards at 90 percent of the width. Sizes below are for 1920x1080.
- **The studio.** Low-key, warm: a dark room, a lamp glowing behind on one side, a plant and a couple of dark vases, the presenter in a dark top lit softly from the front, a microphone on an arm in frame. Their own room is fine if it is dim and warm with one practical light behind.
- **The sweep.** The signature backdrop for every overlay: white `#FFFFFF` with a soft blue gradient sweeping up from the bottom-left (deep blue `#1A3FB8` through blue `#2F6FEA` to sky `#8FC1FF` and white).
- **Bullet cards.** A white rounded card (about 26 px corners, soft shadow) on the sweep: on the left the presenter in a rounded inset (about 300x400), on the right an italic intro line and two to four bullets with one or two key words in blue.
- **Chapter cards.** A big blue number with a full stop ("02.") and a two-line title in near-black, on the sweep or white.
- **Snippets.** Screenshots of an article or report on white, one sentence highlighted in yellow `#F4F06A`, the camera pushing in on it.
- **Screen shares.** The screen inside a thin bright blue edge on the sweep, the presenter in a small rounded bubble at the bottom right, red boxes `#E5322D` around what matters, a small chapter badge (blue number plus title) popping up at the bottom.
- **The hook.** The old way shown as a screenshot crossed out with a thick red X, big white words with one red word ("completely dead") over it, then a fast teaser of later moments blurred under a blue "LATER IN THE VIDEO" pill.
- **Colour count.** White, blue range, near-black, yellow highlight, red marks. If I said yes to a site's brand, its colour replaces the blue.

### On-screen type (set in code)

- **Font:** Inter (free). Bullets about 46 px SemiBold, key words in blue; the card intro line about 34 px Medium italic; chapter numbers about 260 px Bold blue, titles about 96 px SemiBold; hook words about 120 px ExtraBold white with a soft shadow, one word red.
- **Pill:** "LATER IN THE VIDEO" about 30 px Bold white on a blue pill with a sky outline.
- **Arrive:** bullets land one at a time with the words that say them; numbers and titles slide in about 100 px from the right in 0.3 s.

## Motion and pacing

- **Talk, then show.** The presenter speaks in takes of 5 to 20 seconds; overlays hold 4 to 8 seconds. Average shot about 11 seconds over a long video, much faster in the hook (a new shot every 1 to 2 seconds).
- **Jump cuts** in the presenter's takes, with a slight punch-in (about 110 percent) on every other cut to hide them.
- **Overlays** cut in hard; the card scales from 97 to 100 percent as it lands, bullets appear one by one, and the camera pushes in very slowly.
- **Screen shares** play at real speed with slow push-ins to the area being used; red boxes draw on around the key button or field.
- **Chapters** start with a chapter card or a badge on the screen share, about every 2 to 4 minutes.
- **How the inspiration is timed** (the first 20 seconds of a 14-minute video, then the pattern repeats; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2 s | The presenter's first line to camera |
  | 2 to 7 s | The old way as a screenshot, crossed out with a red X |
  | 7 to 11 s | "Completely dead in 2026" slams over it |
  | 11 to 17 s | "Later in the video": a bullet card, screen shares, blurred under the pill |
  | 17 to 20 s | A calendar and a stats screen, back to the presenter |
  | after | Presenter takes alternate with bullet cards, highlighted snippets, numbered chapter cards and screen shares with the face bubble, to the end |


## Sound

I could not transcribe the inspiration. From its levels and frames: the presenter's voice runs the whole time, with quiet music under it and short effects on the hook and on overlays.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Get word-level timings with it. Normally the presenter's own recorded voice is the voice-over. Use Bill only for an avatar video. Direct it as direct, energetic and conversational, about 170 words a minute.
- **Music:** one chill lo-fi bed, no vocals. Use `sounds/music.ogg` (2 min 10 s, loop it) unless I ask for a new one. Low: about 24 LU under the voice, louder (about 14 LU under) in the hook and on chapter cards.
- **Sound effects:** mostly in the hook and on overlays; during long presenter takes, none. Use the set in `sounds/` (`whoosh.ogg`, `thud.ogg`, `pop.ogg`, `click.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | An overlay or chapter card cutting in, the teaser montage | "A quick clean swish" |
  | Thud | The red X and the big hook words slamming in | "A short deep muffled thud" |
  | Pop | Each bullet landing, a chapter badge popping up | "A tiny soft UI pop" |
  | Click | A red box drawing on, a click in a screen share | "A small dry click" |

  Put each effect's loudest point exactly on the frame where the thing lands, flips or is clicked.
- **Mix:** voice normalised to about -16 LUFS. Whoosh about 18 dB under the voice, thud about 10 dB under, pop about 22 dB under, click about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the script at about 170 words a minute: a hook (the old way, why it is dead, a promise, a "later in the video" teaser), then numbered chapters, each with the point, one statistic with its source, and the steps on screen, then a short outro. Keep every fact in the source and keep each source's link. Mark which lines are said to camera, which become a bullet card, a snippet or a chapter card, and which are over a screen share. Show it to me as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** For each line: presenter take or overlay type, the card's words (bullets in their final form, key words marked), the screen recording and the moment to push in on, red boxes, and sounds. Save it as `storyboard.md`.
3. **Cost check.** Your own recording is free; with HeyGen, give the credit cost of the face share I chose. Tell me the total and recommend recording myself for long videos.
4. **Sheet.** Build one frame per overlay with `kit/sweep.py` (`bullet_card()`, `section_card()`, `pill()`, `sweep_bg()`), plus a still from each presenter take, numbered, with three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Takes.** Cut my recording into takes, remove pauses and mistakes, add punch-ins on every other cut. Get word timings with Whisper so bullets land with their words.
6. **Overlays.** Render every card at 30 fps from `kit/sweep.py` with my face inset taken from the same take (crop and round it); screen shares inside the blue edge with the face bubble bottom right.
7. **Check frames.** Compare with `examples/keyframes/` and `reference/`. Fix any card with more than four bullets, blue key words that are not the key words, unreadable screen text (push in further), and a face bubble covering what is being shown (move it to another corner).
8. **Sound.** Place the effects on overlays and the hook, add the music low under the voice, and mix.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio, plus a chapter list with time codes for YouTube. Tell me what it cost.

## Do's and don'ts

- Do keep the presenter's room dim and warm, with one light behind.
- Do put every overlay on the blue sweep.
- Do keep cards to two to four bullets with one or two blue key words each.
- Do show the presenter's face in every card and in a bubble on screen shares.
- Don't fill cards with paragraphs; quote one highlighted sentence instead.
- Don't play music loud under the talking parts.
- Don't copy the inspiration's presenter, wording, tools or numbers. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names or screens.
- Every overlay uses the same sweep, card radius and blue.
- Every statistic shown has its source.
- Bullets land as they are said.
- Every on-screen word is spelled right, no text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
