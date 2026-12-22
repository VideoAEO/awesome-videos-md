# Cobalt Comet video style

A launch style for software that builds things from a prompt. Everything sits on black, lit by pools of one cobalt blue. Words arrive one at a time. A spark of light runs round a prompt bar, the request types itself, features slide past under glowing glass cards, and labels fill a grid of cards. One button press floods the screen with light, the finished product appears on a phone, and the spark comes back to draw the logo.

## At a glance

| | |
|---|---|
| **Good for** | Launches of AI tools, app builders and developer products, 20 to 45 seconds. |
| **Not good for** | Tutorials, talking-head videos and warm, playful brands. |
| **Best audience** | Founders, developers and early users, on a launch post, X, LinkedIn or a home page. |
| **Pros** | Looks premium with nothing but code: no image or video model. Fast and easy to follow, one idea per beat. |
| **Cons** | Needs a strong, cool brand colour. Every video in this style looks dark and techy. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/cobalt-comet
```

Then open and look at every image in `styles/cobalt-comet/reference/` and pull a few frames from `styles/cobalt-comet/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/cobalt-comet/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Words, comet, glass cards, card floor and phone | **Code: HTML, CSS and SVG in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Your product screens | Screenshots you send, redrawn as clean cards in code | Made-up cards in the same style (general vibe only) |
| Sound effects | The set in `sounds/`: whoosh, click, typing, boom. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Poppins font (in `kit/fonts/`) | Free |

No image or video model is needed: everything is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo (short), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the one request a user would type, three or four features, and 3 to 6 product screenshots (1600 px wide or more) | Brand colour, a web address |
| Product demo | The same as a promo, plus the steps of one flow, one screenshot per step | Real figures for the cards |
| Social short | Product name and the one request | A logo, one screenshot |

**General vibe (no screenshots):** a social short can use plain made-up cards (a list, a chart, a checklist). Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean dark cards in code so the text stays sharp when the camera moves.

**Does not make:** explainer of an idea with no product, thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up prompt-to-app builder called "Brimloft" building a booking app for a made-up bike shop, "Spoke & Mend". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (25 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the corner brackets, the comet's tail, the sliding line, the grid filling, the card floor and the orbit |
| `kit/` | The code for all six moves | Start from this code. Change the words, cards and logo; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my request and my features, not our bike shop and app builder.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the feature line under the card, put the phone full height, and keep words in the middle third. Sizes below are for 1920x1080; scale them to the short side.
- **The stage.** Pure black `#02040A`, lit by soft pools of cobalt `#2F6BFF` at the edges, under a card or across the floor. No texture or pattern: light does the work. The opening lines sit under a soft grey spotlight `#9699A5` that turns blue.
- **One accent.** Everything is one blue (cobalt `#2F6BFF`, deep `#1C3FD9`), white `#F4F6FA` and grey. Ice blue `#9EC3FF` marks the key word. Words still to come are ghost grey `#3A3D45`. If I said yes to a site's brand, swap the cobalt for its main colour when it is strong and cool; otherwise keep cobalt and say why.
- **The comet.** A white head `#EAF2FF` with a soft glow and a blue tail that fades behind it. It draws the prompt bar at the start and the logo at the end.
- **Glass cards.** Dark fill `#0F1526` to `#070A13`, a thin blue rim, a 22 px cobalt glow, rounded corners. Quiet grey labels, one white title, small blue chips and bars.
- **The phone.** The finished product, as a clean dark phone with real-looking screens, turning slowly in blue side light.
- **The floor.** A band of blue light at the bottom of the frame under the close and the launch.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Poppins (free, Google Fonts).
- **Word-by-word lines:** Medium, about 100 px, white, two to four words. One word per line can swap to Light Italic.
- **Prompt text:** Regular, about 50 px, white, the last few words in ice blue.
- **Feature line:** Regular, about 60 px; the current item white, the others ghost grey.
- **Big closing lines:** SemiBold, 170 to 185 px, white fading to pale blue, letters slightly tight.
- **Cards:** 15 to 20 px at 1080p.

## Motion and pacing

- **Words arrive:** each word slides in about 27 px from the right and sharpens from a blur in 0.24 seconds, 0.18 to 0.24 seconds apart. The line widens as it grows, so it stays centred. Corner brackets close round the line in about 0.36 seconds.
- **Hand off:** the full stop lights up blue and glides to the centre, and becomes the comet.
- **The comet draws the bar:** the dot grows for 0.3 seconds, rises to the bar's top edge, then runs the whole outline in about 0.85 seconds, fast in the middle, with a glowing tail. A blue glow sweeps through the bar from left to right.
- **Typing:** the request types at about 15 letters a second while the camera pushes in to about 1.34x and follows the cursor.
- **Feature line:** moves one item about every 1.15 seconds, on the beat, in 0.42 seconds. Above it, one glass card at a time grows from 90% and sharpens in 0.32 seconds; the old one lifts and blurs away in 0.22 seconds.
- **Label grid:** a word arrives blurred in cobalt and settles to white in about 0.5 seconds. Solid blue blocks pop into cells around it 0.07 seconds apart, with a small overshoot, and each turns into a card 0.2 seconds later. Every 1.2 seconds a new label and set arrive.
- **The press:** the button dips to 92% for a tenth of a second, three rings spread out and a near-white light floods the middle for about a second. Small cards fan out over a tilted floor, pour back into the centre, and the finished product sharpens from a blur on a phone that turns as it scrolls.
- **The close:** two big lines rise in half a second apart, then blur and fold to the centre in 0.3 seconds. The comet runs almost a full circle in 0.9 seconds and parks in the gap as the logo's dot. The ring slides left in 0.55 seconds and the name wipes out from behind it in 0.47 seconds. The web address fades in under it.
- **Between scenes:** the old scene pushes in and blurs for 0.2 seconds while the next one comes up. Never a hard cut.
- **Pacing:** 3 to 10 seconds of opening words, then one beat about every 1.15 seconds. 25 to 45 seconds in all.

## Sound

Music carries it, with many soft effects on the beats. Our example has fourteen effects in 25 seconds.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 14 dB quieter than it and drop half the swishes.
- **Music:** steady electronic, 110 to 115 beats a minute, no vocals, lifting as the features start. Use `sounds/music.ogg` (75 seconds, 114 beats a minute, it lifts 10 seconds in) unless I ask for a new one. Start it so the lift lands as the feature line starts.
- **Sound effects:** soft and short, on the moves.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Whoosh | The comet, each feature step, cards fanning out, the orbit | "A short soft airy swish, no tone" |
  | Typing | The request typing in (trim to its length) | "Quiet laptop keyboard typing, steady, no clicks of a mouse" |
  | Click | The full stop, each grid label, the button press, the logo dot parking | "A soft dry key click, no tone" |
  | Boom | The one big press (only once) | "A deep soft low thump with a short tail, no tone" |

- **Mix:** about -15 LUFS, true peak -1.5 dB or lower. Effects sit 14 to 25 dB under the music's level (the boom loudest). The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: an opening line in two parts (four words, then a turn), the one request a user would type, three or four features (two to four words each), three labels for the grid with what each shows, the press and the finished product, then two short closing lines, the name and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the cards it shows, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Cards.** Redraw my screenshots as clean dark cards in code (`card()` in `kit/cc.js`), one per feature and four per grid label, and the phone screens for the launch.
5. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `words`, `prompt`, `strip`, `grid`, `launch`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`). Line the music's lift up with the feature line, then add the effects.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do let each word arrive on its own, from a blur, and keep the line centred as it grows.
- Do light the black with pools of one blue: at the edges, under a card, across the floor.
- Do show one glowing card at a time above the feature line, with a thin blue rim.
- Do type the real request, with its last few words in ice blue.
- Do land each feature on the beat, about once a second.
- Do save one big flood of light for the turn to the finished product.
- Don't fill the black with texture or patterns. Light does the work.
- Don't use a second accent colour. Everything is one blue, white and grey.
- Don't show long sentences. Two to four words per line.
- Don't cut hard between scenes. Every change blurs or flies through.
- Don't copy the example's bike shop, app builder, words or name. Copy the look.

## Style values

```yaml
style: Cobalt Comet
format: 16:9
stage: { bg: "#02040A", light: cobalt pools at the edges, opening: soft grey spotlight }
colour:
  accent: "#2F6BFF"        # swap for a strong, cool brand colour
  deep: "#1C3FD9"
  highlight: "#9EC3FF"     # the one word that matters
  comet: "#EAF2FF"
  text: "#F4F6FA"
  ghost: "#3A3D45"         # words still to come
  card: { fill: "#0F1526 to #070A13", rim: 1px rgba(110,155,255,.55), glow: 22px cobalt }
type:
  font: Poppins            # free, Google Fonts
  lines: { weight: 500, size: 100px at 1080p, 2-4 words, centred }
  swap-word: { weight: 300, style: italic }
  prompt: { weight: 400, size: 50px at 1080p, last words in highlight }
  feature-line: { weight: 400, size: 60px at 1080p, current white, others ghost }
  closing: { weight: 600, size: 170-185px at 1080p, white to pale blue }
motion:
  word-in: { slide: 27px at 1080p, blur: 9px to 0, time: 0.24s, step: 0.18-0.24s }
  comet-trace: { grow: 0.3s, trace: 0.85s ease in-out, tail: 120-320px }
  typing: 15 letters a second, camera pushes to 1.34x following the cursor
  feature-step: { every: 1.15s, slide: 0.42s ease in-out }
  card-in: { from: 0.9 scale + 10px blur, time: 0.32s }
  label-grid: { blocks: 0.07s apart, block to card: 0.2s, swap: every 1.15-1.2s }
  press: { dip: 92%, flood: 1s, rings: 3 }
  logo: { orbit: 0.9s, slide: 0.55s, name wipe: 0.47s }
  scene-change: blur and push, 0.2s
pacing: { opening words: 3-10s, then one beat every ~1.15s, total: 25-45s }
sound:
  music: { steady electronic, 110-115 bpm, lifts as the features start }
  sfx: [soft swish, typing, key click, one low boom on the press]
  per-minute: 30-70
  master: { loudness: -15 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/cobalt-comet/) again and compare: every move in your video matches its clip there.
- The comet's head and tail stay smooth all the way round, and no frame repeats or jumps (compare each frame with the one before).
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Every line stays centred as its words arrive.
- Only one accent colour is used, plus white and grey.
- Card text reads at phone size, and no card covers the feature line.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
