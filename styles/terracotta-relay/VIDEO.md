# Terracotta Relay video style

A calm, warm style for showing an assistant or app doing a job for you. Everything sits on a flat oat stage. One short serif line sets the scene, then your request appears as one big terracotta chat bubble. The camera pulls back to a phone, the phone steps aside, and a laptop slides in beside it while a hand-drawn squiggle shows the work going on between them. The answer streams back on the phone with the finished file, and the name closes on a hand-drawn loop.

## At a glance

| | |
|---|---|
| **Good for** | Assistants, automations and apps that do a job for you: the ask, the work, the result. 20 to 75 seconds. |
| **Not good for** | Loud, fast launches and talking-head videos. |
| **Best audience** | Busy people who would hand off a task, on a home page, LinkedIn, X or a launch post. |
| **Pros** | Calm and easy to follow: one job, start to finish. Drawn in code, no image or video model. |
| **Cons** | Slow and gentle by design. Needs a warm brand colour to look right. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/terracotta-relay
```

Then open and look at every image in `styles/terracotta-relay/reference/` and pull a few frames from `styles/terracotta-relay/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/terracotta-relay/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Serif lines, chat bubbles, phone, laptop and app windows | **Code: HTML, CSS and SVG in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Your app screens | Screenshots you send, redrawn as clean windows in code | Made-up windows in the same style (general vibe only) |
| Sound effects | The set in `sounds/`: pop, tick, swap, scribble, mark. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, Source Serif 4 and DM Sans (in `kit/fonts/`) | Free |

No image or video model is needed: everything is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer (how a tool helps), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), one to three jobs a user would ask for, and for each job the 2 or 3 steps it takes and the result. 2 to 4 product screenshots (1600 px wide or more) | Brand colour, a web address |
| Product demo | The same as a promo, plus one screenshot per step of each job | Real file names and figures |
| Explainer | The idea in one or two sentences and one example job | A logo, one screenshot |
| Social short | Product name and one job | A logo |

**General vibe (no screenshots):** an explainer or social short can use plain made-up windows (a file list, a sheet, an email). Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean light windows in code so the text stays sharp when the camera moves.

**Does not make:** thought leadership, testimonials or anything with a face. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up phone app called "Ferrow" that runs jobs on your own laptop: it turns seven invoices into one sheet and emails it to an accountant. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the word rise, the pull back, the phone stepping aside, the streaming answer, the headline lift and the loop mark |
| `kit/` | The code for all six moves | Start from this code. Change the words, windows and name; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my jobs and my screens, not our invoices and accountant.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, put the laptop above the phone during the work, with the squiggle running down between them, and keep the serif lines to the middle third. Sizes below are for 1920x1080; scale them to the short side.
- **The stage.** Flat oat `#E2D8CB`. No texture, gradient or glow. Only one thing on it at a time.
- **One accent.** Terracotta `#C6603F` is for my words only: my chat bubble and the logo mark. The squiggle is a lighter terracotta `#D2694A`. Ink `#1A1714` for every serif line. If I said yes to a site's brand, swap the terracotta for its main colour when it is warm; otherwise keep terracotta and say why.
- **The phone.** A cream card `#FCF8F3` fading to blush `#F7E6DD` at the bottom, about 900 px tall at 1080p, rounded 57 px, a soft shadow. Header: app name, a small green status pill. My bubbles are terracotta on the right; answers sit in white bubbles on the left. A white input bar at the bottom.
- **The laptop.** A flat light laptop, screen about 1000 px wide, thin cream bezel. The wallpaper is a flat cool colour with thin white contour lines: sage `#B9CDBF`, sky `#8FB3D6` or lilac `#CFCBDD`, a new one for each job. Apps are clean white windows with three grey dots, light grey headers and plain rows.
- **The squiggle.** A hand-drawn terracotta loop line, 4 to 5 px at 1080p, round ends. It underlines a key word, means "working" between the phone and the laptop and inside a small white bubble, and joins the drawings on the headline.
- **Line drawings.** Simple ink outlines of a phone and a laptop, 3 px, with one terracotta and one sage fill.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fonts:** Source Serif 4 for the story, DM Sans for anything inside the app (both free, Google Fonts, in `kit/fonts/`).
- **Scene line:** Source Serif 4 Regular, about 63 px, ink, two short lines, centred.
- **Headline:** Source Serif 4 Regular, about 87 px, two lines.
- **Name:** Source Serif 4 Regular, about 117 px, beside the loop mark. Web address in DM Sans, about 25 px, stone `#8C847B`.
- **Big ask:** DM Sans Regular, about 36 px, cream on terracotta, three short lines.
- **Inside the phone and windows:** DM Sans, 12 to 16 px at 1080p. Never bold except a file name or a total.

## Motion and pacing

- **Scene line:** each word fades in and rises about 14 px in 0.34 seconds, 0.09 seconds apart. The second line starts about 0.4 seconds after the first. A hand-drawn underline draws under the key word in 0.45 seconds. Hold about 1.6 seconds, then cut straight to the big ask.
- **Big ask:** the bubble rises about 45 px and grows from 90% with a small overshoot in 0.45 seconds, then drifts up about 21 px while it is read. The phone fades in round it in 0.35 seconds, then the camera pulls back from 2.3x to 1x in 0.5 seconds (ease in and out), so the big bubble lands as the first message in the chat.
- **The hand-off:** the phone shrinks to 62% and slides right in 0.48 seconds while the laptop slides in from the left in 0.55 seconds with a strong ease-out. A short "On it" answer streams in. The squiggle between them draws on and off, one cycle every 0.9 seconds, for as long as the work goes on. A small white bubble on the phone holds a tiny squiggle doing the same.
- **On the laptop:** one app window at a time. Each rises about 21 px and grows from 96% in 0.3 seconds; the old one fades in 0.15 seconds. About 1.7 seconds per window. Rows highlight or fill one by one, 0.11 to 0.12 seconds apart; an address types at about 26 letters a second; a Send button dips to 92% and turns green. The laptop slowly zooms in by 3.5% over the scene.
- **The answer:** the laptop slides out left and the phone grows back to the middle in 0.55 seconds. The working bubble shrinks away, the answer appears about 10 words a second with its bubble growing a line at a time, then a file card rises about 15 px and fades in, and a green tick draws itself in 0.35 seconds.
- **Headline:** a small squiggle draws in 0.5 seconds, each line rises about 24 px and fades in in 0.45 seconds, 0.35 seconds apart, then the headline lifts about 190 px in 0.55 seconds. Two line drawings slide in from the sides in 0.6 seconds and the squiggle joins them in 0.5 seconds.
- **Close:** a terracotta stroke runs in and ties itself into a loop in 0.75 seconds; the name rises in letter by letter, 0.055 seconds apart, about 33 px each; the web address fades up 0.9 seconds later.
- **Between scenes:** the ask, the hand-off and the answer carry on from each other with no cut. Only the scene line cuts straight to the big ask. A short cross-fade (0.27 seconds) leads into the headline and the close.
- **Pacing:** each job gets four beats: scene line about 2.5 seconds, big ask about 2 to 3.5 seconds, the work 6 to 13 seconds, the answer 3 to 7 seconds. One to three jobs, then the headline and the name. 20 to 75 seconds in all.

## Sound

Light music carries it, with only a few soft effects. Our example has fourteen effects in 25 seconds.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 14 dB quieter than it and drop the swaps.
- **Music:** light, plucky or piano-led, 95 to 110 beats a minute, no vocals. Use `sounds/music.ogg` (40 seconds, bubbly piano, fades out at the end) unless I ask for a new one; for longer videos loop it or use the full track named in `sounds/README.md`.
- **Sound effects:** soft and short, on the moves.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Pop | The big ask landing (once per job) | "A soft round bubble pop, warm, no tone" |
  | Tick | Each answer, the file card, the Send press | "A tiny soft wooden tick" |
  | Swap | The laptop sliding in or out, each new window | "A short soft paper swish" |
  | Scribble | The underline and the squiggle starting to work | "A short pencil scribble on paper" |
  | Mark | The loop mark on the close | "A small soft chime, one note" |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. Effects sit 15 to 24 dB under the music (the pop and the Send tick loudest). The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** For each job write: a scene line in two short sentences (where the job lives, where I am), the request as I would type it (three short lines), a one-line "On it" answer, the 2 or 3 steps on the laptop (which app, what fills in), the final answer in one or two sentences and the file or result it hands back. Then a two-line headline, the name and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the windows it shows, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Windows.** Redraw my screenshots as clean white windows in code (see the windows in `kit/relay.html`), one per step, and the answer's file card.
5. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `line`, `ask`, `relay`, `reply`, `open`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. The chat that runs through `ask`, `relay` and `reply` is one list, `chat()` in `kit/tr.js`, so the three scenes join with no jump. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`), then add the effects.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the stage flat oat with only the one thing that matters on it.
- Do say the scene in one short serif line before every job.
- Do show the request as one big terracotta bubble first, then pull back to the phone.
- Do put the phone and the laptop side by side while the work happens, with the squiggle between them.
- Do let the answer arrive a few words at a time, then show the result as a card.
- Do change the laptop wallpaper colour for each new job.
- Don't use bold or heavy type for the story. The serif stays regular weight.
- Don't add gradients, glows or texture to the oat stage.
- Don't use terracotta for anything but my words and the squiggle.
- Don't fill the laptop screen with tiny real screenshots. Redraw them as clean, simple windows.
- Don't cut hard inside the work. The ask, the work and the answer carry on from each other.
- Don't copy the example's invoices, accountant, words or name. Copy the look.

## Style values

```yaml
style: Terracotta Relay
format: 16:9
stage: { bg: "#E2D8CB", texture: none }
colour:
  accent: "#C6603F"        # your messages and the logo mark; swap for a warm brand colour
  squiggle: "#D2694A"
  ink: "#1A1714"
  phone: { fill: "#FCF8F3 to #F7E6DD", radius: 38px at 720p, shadow: soft }
  wallpapers: ["#B9CDBF", "#8FB3D6", "#CFCBDD"]   # one per job, with thin white contour lines
  done: "#5E9A66"
type:
  story: Source Serif 4    # free, Google Fonts, regular weight only
  app: DM Sans             # free, Google Fonts
  scene-line: { size: 63px at 1080p, 2 lines max }
  headline: { size: 87px at 1080p }
  name: { size: 117px at 1080p }
motion:
  word-in: { rise: 14px, time: 0.34s, step: 0.09s }
  underline: { draw: 0.45s }
  bubble-in: { rise: 45px, from: 0.9 scale, time: 0.45s, overshoot: small }
  pull-back: { from: 2.3x, to: 1x, time: 0.5s, ease: in-out }
  phone-aside: { scale: 0.62, time: 0.48s }
  laptop-in: { slide: from left, time: 0.55s, ease: strong out }
  squiggle-work: { cycle: 0.9s, draw on then off }
  window-in: { rise: 21px, from: 0.96, time: 0.3s, every: ~1.7s }
  stream: ~10 words a second
  name: { letter step: 0.055s, rise: 33px }
  # sizes are at 1920x1080
pacing: { scene line: ~2.5s, ask: ~2s, work: 10-13s, reply: 3-7s, total: 20-75s }
sound:
  music: { light plucky, 95-110 bpm, no vocals }
  sfx: [soft pop, tick, window swish, pencil scribble, small chime on the mark]
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice-only-if-you-add-one: { name: "Bill - Warm, Trusted, Authoritative", id: qPESHlSSuE2QWQXMt6DT }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/terracotta-relay/) again and compare: every move in your video matches its clip there.
- The big bubble and the chat bubble have the same line breaks, so the pull back shows no jump (compare the frames either side of it).
- The phone and the chat are in exactly the same place where one scene ends and the next begins.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- The squiggle never vanishes completely while the work is going on.
- Only terracotta is warm; the only cool colour is the laptop wallpaper.
- Window text reads at phone size, and no window covers the squiggle.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
