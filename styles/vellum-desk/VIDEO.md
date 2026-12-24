# Vellum Desk video style

A calm launch style for AI assistants that do the work for you. The whole film sits on one warm cream page. A request types itself into a light card, a grey status line shimmers, and jobs arrive in rows and tick off one by one while small helper chips glow. One permission card, two slim notices, then the answer arrives in a book-like serif with the chosen option lit in teal. Big past-tense words close it out beside a column of app screens.

## At a glance

| | |
|---|---|
| **Good for** | Launches and demos of AI assistants and agents that do a task for you, 25 to 90 seconds. |
| **Not good for** | Loud consumer ads, dark or neon brands, and talking-head videos. |
| **Best audience** | Buyers who want to trust a tool before they try it: on a home page, a launch post or LinkedIn. |
| **Pros** | Looks calm and premium with nothing but code. Shows the product really working, step by step. |
| **Cons** | Slow by design. Needs a real request and real steps to show, or it feels empty. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/vellum-desk
```

Then open and look at every image in `styles/vellum-desk/reference/` and pull a few frames from `styles/vellum-desk/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/vellum-desk/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Cards, screens, shimmer, serif lines and cursor | **Code: HTML, CSS and SVG in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Your product screens | Screenshots you send, redrawn as clean light screens in code | Made-up screens in the same style (general vibe only) |
| Sound effects | The set in `sounds/`: tick, click, pop, done. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Geist and Newsreader fonts (in `kit/fonts/`) | Free |

No image or video model is needed: everything is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo or mark (SVG, or PNG 1000 px wide or more), one request a user would really type, the three or four steps your product takes, the finished result, and 3 to 6 product screenshots (1600 px wide or more) | Brand colour, a web address, one closing line |
| Product demo | The same as a promo, plus one screenshot per step and any permission the product asks for | Real figures for the option cards |
| Social short | Product name, the request and the result | A logo, one screenshot |

**General vibe (no screenshots):** a social short can use plain made-up screens (a list, a table, a calendar week). Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean light screens in code so the text stays sharp while the camera drifts.

**Does not make:** explainer of an idea with no product, thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up assistant called "Fernwork" that finds and books a spring market stall for a made-up pottery studio, "Larch Ceramics". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (28 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the typing, the shimmer band, rows arriving, the cursor on the switch, the pale newest words and the closing blur |
| `kit/` | The code for all seven moves | Start from this code. Change the words, screens and mark; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my request and my steps, not our pottery studio and market stall.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the big word over the screens column, keep cards full width with 8% margins, and put toasts in the lower third. Sizes below are for 1920x1080; scale them to the short side.
- **The page.** One warm cream page `#F9F7F3` for the whole film. No texture, no gradient, no dark scenes. The camera drifts slowly the whole time, 2 to 5%, and never stops dead.
- **Cards.** Near-white `#FCFBF8`, a 1 px warm edge, rounded corners (about 22 px), and a wide, faint shadow (0 24px 70px, brown at 9%). Chips and pills are chip grey `#F1EEE8` with warm grey `#8A8780` text.
- **One quiet accent.** Teal `#2E6763` marks what is working or chosen: a row's label, a tick, the chosen card's edge. Its shimmer is light teal `#5E9590`; a busy chip glows `#C8E0E0`. Green `#15A513` appears once, when a connection switches on. If I said yes to a site's brand, swap the teal for its main colour when it is calm and mid-dark; otherwise keep teal and say why.
- **Text.** Ink `#1F1E1B` for main lines, warm grey for labels and waiting words.
- **App screens.** In the big-word scene only: a column of 4 product screens, light and dark in turn, so the column never looks flat.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fonts:** Geist for the interface, Newsreader for answers and big lines (both free, Google Fonts).
- **Request:** Geist Regular, about 32 px, ink, one sentence; the key words turn SemiBold.
- **Status line:** Geist Regular, 54 px shrinking to 22 px, warm grey.
- **Task rows:** Geist Regular, about 36 px: a short bold label in teal (such as "11 markets"), then grey words.
- **Answer:** Newsreader Regular, about 50 px, ink, word by word.
- **Big word:** Newsreader Regular, about 145 px, letters slightly tight (-0.025em), one past-tense word with a full stop.
- **Chips and labels:** Geist, 18 to 22 px.

## Motion and pacing

- **Card in:** fades in from 95.5% size in 0.28 seconds, easing out.
- **Typing:** about 50 letters a second. The key words turn semibold as they land.
- **Cursor:** glides in over 0.7 seconds, slowing as it lands. A press dips the button to 94% for a tenth of a second.
- **Shimmer:** a lighter band, 20 to 30% of the word's width, sweeps left to right in about 0.9 seconds. Two passes on the status line, one running pass on each busy label.
- **Status steps aside:** after two passes it shrinks to a small heading in the top left in 0.5 seconds, and the first row fades in under it.
- **Rows:** one every 0.36 seconds, each fading in and rising 14 px in 0.32 seconds. Helper chips sit in a column on the right and glow softly while their row works. At the end each row's icon turns into a teal tick, 0.28 seconds apart.
- **Permission:** a card rises 14 px. The cursor flips a switch: the knob slides and the track turns green in 0.25 seconds. The card lifts and blurs away in 0.35 seconds, and two slim toasts rise 16 px in the lower half, 0.45 seconds apart.
- **Answer:** serif words arrive at about 13 a second, the newest four still pale. Three option cards rise 0.16 seconds apart; the chosen one gets a teal edge and glow while the others fade back, and its pill shimmers "Booking" before turning solid teal.
- **Big words:** one past-tense word every 1.5 seconds, sharpening from a 6 px blur and pale grey to ink. The screens column flows down at about 54 px a second at 1080p.
- **The close:** one serif line sharpens from a blur; its full stop grows into a round dark mark, with the product name under it.
- **Between scenes:** a 0.3 second crossfade on the same page. Never a hard cut.
- **Pacing:** one request, the work and the result. 25 to 95 seconds in all; our example is 28.

## Sound

Calm music carries it. Most moments are silent apart from the music; effects sit only on the moves that finish something. Our example has 18 soft effects in 28 seconds.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 14 dB quieter than it and keep only the clicks.
- **Music:** a calm electronic bed, about 110 beats a minute, no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for a new one. Fade it in over 0.6 seconds.
- **Sound effects:** short and soft.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Tick | A row arriving, an option card rising, the big word swapping | "A tiny soft wooden tick, very short, no tone" |
  | Click | A button press, the switch | "A soft dry interface click, no tone" |
  | Pop | The request card appearing, each toast, the closing mark | "A gentle soft pop, short, warm" |
  | Done | A job finishing: the ticks, the switch turning green, "Booked" | "A short soft two-note confirm chime, quiet" |

- **Mix:** about -15 LUFS, true peak -2 dB or lower. Gains in our example: music -3 dB, clicks -8 dB, ticks -9 to -19 dB, done -14 to -15 dB, pops -17 to -22 dB, then the whole mix normalised to -15 LUFS. The levels are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: four or five big past-tense words for what the product did, the one request a user would type (one sentence, two key phrases in bold), a short status line, four task rows (a short bold label and a few grey words each, with a helper name), one permission if the product asks for one, two short notices, a two-sentence answer with three options, then one closing line and the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the screens it shows, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Screens.** Redraw my screenshots as clean light screens in code for the screens column, and set my real request, rows and answer in the cards.
5. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `verbs`, `ask`, `status`, `jobs`, `connect`, `answer`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`). Our order: big words, request, status, rows, permission, answer, close. Then add the effects.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do keep the whole film on one warm cream page.
- Do let the request type in full, with its key words in semibold.
- Do use a serif only when the assistant answers and for the big closing lines.
- Do keep one quiet accent colour for what is working or chosen.
- Do move the camera slowly the whole time: a small drift and a gentle push.
- Do stack light cards and toasts with wide, faint shadows.
- Don't use a dark or pure white background.
- Don't use bright colours or gradients. Glow stays soft and teal, on a busy chip or the chosen card.
- Don't cut hard between scenes. Fade and drift instead.
- Don't add a sound to every move. Most moments are silent apart from the music.
- Don't copy the example's pottery studio, market stall, words or name. Copy the look.

## Style values

```yaml
style: Vellum Desk
format: 16:9
stage: { bg: "#F9F7F3", one page for the whole film, camera drifts and pushes 2-5% }
colour:
  card: "#FCFBF8"          # 1px warm edge, shadow 0 24px 70px rgba(70,55,30,.09)
  ink: "#1F1E1B"
  grey: "#8A8780"
  chip: "#F1EEE8"
  accent: "#2E6763"        # swap for a calm brand colour
  shimmer: "#5E9590"
  glow: "#C8E0E0"
  done: "#15A513"          # once, for a finished connection
type:
  ui: Geist                 # free, Google Fonts
  serif: Newsreader         # free, Google Fonts
  request: { size: 32px at 1080p, one sentence, key words 600 }
  rows: { size: 36px at 1080p, short bold label in accent with shimmer, chips in a right column }
  status: { size: 54px shrinking to 22px at 1080p, grey }
  answer: { serif, 50px at 1080p, word by word, newest 4 words pale }
  big-word: { serif, 145px at 1080p, letter-spacing -0.025em }
motion:
  card-in: { from: 0.955 scale, time: 0.28s ease-out }
  typing: 50 letters a second
  cursor: { glide: 0.7s ease in-out, press: 94% for 0.1s }
  switch: { knob slide + track to green: 0.25s }
  shimmer: { band: 20-30% of the word, pass: 0.9s }
  status-shrink: 0.5s ease in-out to top left
  rows: { every: 0.36s, rise: 14px, time: 0.32s }
  answer-words: 13 a second
  toast: { rise: 16px, time: 0.35s, stack gap: 0.45s, lower half }
  big-word-swap: { every: 1.5s, blur: 6px to 0, grey to ink }
  screens-column: 54px a second
  scene-change: crossfade 0.3s on the same page
pacing: { one request, the work and the result per story, total: 25-95s }
sound:
  music: { calm electronic bed, about 110 bpm }
  sfx: [soft tick, click, gentle pop, done chime]
  per-minute: 10-40          # the original has about 12; a short example can carry more
  master: { loudness: -15 LUFS, true-peak: -2dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/vellum-desk/) again and compare: every move in your video matches its clip there.
- The camera drift is smooth, and no frame repeats or jumps (compare each frame with the one before).
- Settled words don't shake or drift against their card (see "Nothing ever shakes" in `playbook.md`).
- The page stays cream from start to end, with no dark scene.
- Only one accent colour is used, plus ink and grey, and green only once.
- Card and row text reads at phone size, and no toast covers a card.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
