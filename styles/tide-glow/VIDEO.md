# Tide Glow video style

A calm launch style for business software, especially AI tools. It opens on a dark night sky filling with notification cards, then breaks into a warm white page with a soft coloured glow along the bottom edge. Titles rise in word by word on a wave. Each chapter shows one product moment on light cards: a request typed and answered, tools landing on a tile floor, a switch that brings a number down, one press to approve. The glow changes colour to mark each new chapter.

## At a glance

| | |
|---|---|
| **Good for** | Launches and feature tours of business software and AI tools, 25 to 75 seconds. |
| **Not good for** | Loud, high-energy promos, talking-head videos and consumer brands that want bold colour. |
| **Best audience** | Buyers and teams at mid-size companies, on a launch post, LinkedIn, a home page or a product page. |
| **Pros** | Looks calm, trustworthy and premium with nothing but code: no image or video model. Easy to follow, one idea per chapter. |
| **Cons** | Slow by design, so it needs a clear story. Cards must stay simple, or the quiet look turns busy. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/tide-glow
```

Then open and look at every image in `styles/tide-glow/reference/` and pull a few frames from `styles/tide-glow/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/tide-glow/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Words, glow, cards, cursor and tile floor | **Code: HTML, CSS and SVG in Chrome**, filmed frame by frame with Playwright, starting from `kit/` | Required, free |
| Your product screens | Screenshots you send, redrawn as clean light cards in code | Made-up cards in the same style (general vibe only) |
| Sound effects | The set in `sounds/`: ping, whoosh, pop, click, typing, chime. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Inter Tight and Inter fonts (in `kit/fonts/`) | Free |

No image or video model is needed: everything is drawn in code. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer (of a product), social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), the problem in one line, three or four product moments (what a user asks or does, and what comes back), and 3 to 6 product screenshots (1600 px wide or more) | Brand colours, a web address, the tools it connects to |
| Product demo | The same as a promo, plus the steps of one flow, one screenshot per step | Real figures for the cards |
| Explainer | Product name, the idea in one line, two or three product moments | A logo, screenshots |
| Social short | Product name and one product moment | A logo, one screenshot |

**General vibe (no screenshots):** an explainer or social short can use plain made-up cards (a request and answer, a list, a gauge). Never show made-up figures as if they were real ones about my product. A promo or demo always needs my real screens; redraw them as clean light cards in code so the text stays sharp.

**Does not make:** thought leadership with no product, or testimonials (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up AI helper platform called "Larkway" (larkway.example), used by a made-up finance team. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (28 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for the night cards, the word wave, badges on the tile floor, the answer arriving, the gauge sweeping and the logo |
| `kit/` | The code for all seven moves | Start from this code. Change the words, cards and logo; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, my words and my screens, not our finance helpers and invoices.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the side title over its picture, keep cards to the middle 80% of the width and the glow along the bottom. Sizes below are for 1920x1080; scale them to the short side.
- **The page.** Warm white `#F2F2ED` behind everything after the opening. A soft cloud of colour rises from the bottom edge, about a third of the frame high, and drifts slowly. It never covers the middle of the frame.
- **The glow, one colour per chapter.** Sky `#AECBE9` for the first chapters and title lines, lilac `#B39DDD`, peach `#F5C0AA` with an amber edge `#EFB66A`, and a pale mint for a cost or saving chapter. Change it at a chapter break, never inside a scene. If I said yes to a site's brand, take the glow colours from its palette, kept soft and pale.
- **The opening.** A night sky, `#15233A` at the top to `#3A6EA3` at the horizon, filling with small dark notification cards. Light then rises from the bottom and turns the sky into the white page.
- **Cards.** White `#FCFCFA`, a thin warm grey edge `#E3E3DD`, corners 16 to 20 px, a very soft shadow. One card or idea on screen at a time.
- **Accents.** Small square app badges in their own colours, one green tick `#2F9E6E`, one red figure for what's late or at risk. Ink `#141414` for titles, the send button and the cursor.
- **The tile floor.** A pale angled (isometric) grid of tiles that badges drop onto, with frosted plates stacked above it.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter Tight for titles, Inter for cards (both free, Google Fonts).
- **Title lines:** Inter Tight Regular, about 125 px, near black, letters slightly tight (-0.03 em), one or two lines, centred.
- **Side titles:** Inter Tight Regular, about 85 px, left aligned beside a picture.
- **Thinking line:** Inter Tight Regular, about 70 px, with a soft light running across it.
- **Typed requests:** Inter Regular, about 40 px at the zoom shown, dark grey, thin caret.
- **Card labels:** Inter Medium, 20 to 30 px. Small print: Inter Regular, 16 to 20 px, grey.

## Motion and pacing

- **Word wave:** each word rises about 0.6 of its height from below its line, clipped at the bottom, in 0.3 seconds with an ease out. The next word starts 0.085 seconds later. The finished line holds about 1.5 seconds, then greys, blurs and fades in 0.3 seconds.
- **Night opening:** dark cards land one by one, about 0.15 to 0.2 seconds apart, each with a soft ping, until the sky is full. A two-line headline waves in on the left. Everything fades, and the light rises from the bottom in about half a second.
- **Cards arrive:** fade up and rise 10 to 12 px in 0.3 seconds. They leave by softening, lifting and fading.
- **Typing:** 22 to 24 letters a second with a thin caret. The cursor glides to the round black send button, which dips to 90% for a tenth of a second.
- **Thinking:** three dots run round a ring while a soft light sweeps across "Looking through your tools", about 1.3 seconds.
- **Answer:** tool badges and a short line first, the line word by word, then rows fade up about 0.3 seconds apart.
- **Tile floor:** the floor fades in from the back corner, badges drop onto tiles 0.09 seconds apart with a small bounce, then three frosted plates lift off 0.2 seconds apart and their labels slide in.
- **Switch and gauge:** the cursor presses a switch, the knob slides in 0.2 seconds, the arc gauge sweeps down from amber to green in about 0.85 seconds while the big number falls with it, and a green chip counts up the saving.
- **Approve:** a card rises into place, a cursor with a name tag glides to the dark button, the button dips, the card blurs out and a toast with a green tick rises in.
- **The close:** the logo's bars slide in one by one, the name waves in, then the end line and the web address.
- **Between scenes:** the old scene softens, lifts and cross-fades in about 0.27 seconds. Never a hard cut.
- **Pacing:** 6 to 9 seconds of dark opening, then a steady loop: a title line on the glow for 2 to 3 seconds, then one product moment for 6 to 10. 25 to 75 seconds in all.

## Sound

Soft music carries it, with many quiet effects: about 90 a minute, mostly pings in the opening.

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. With a voice, keep the music about 15 dB quieter than it and drop most of the whooshes.
- **Music:** a soft electronic pulse, 100 to 125 beats a minute, no vocals. Use `sounds/music.ogg` unless I ask for a new one.
- **Sound effects:** soft and short, on the moves.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Ping | Each night card landing, the answer arriving, the toast | "A soft short notification ping, glassy, no melody" |
  | Whoosh | Scene changes, title lines leaving, cards lifting away | "A very soft short air swish, no tone" |
  | Pop | Badges dropping, plates lifting, answer rows | "A tiny soft pop, dry, no tone" |
  | Click | The send button, the switch, the approve button | "A soft dry button click" |
  | Typing | A request typing in (trim to its length) | "Quiet laptop keyboard typing, steady" |
  | Chime | The logo landing (only once) | "A gentle bright two-note chime, short" |

- **Mix:** about -16 LUFS, true peak -1.5 dB or lower. Effects sit 18 to 28 dB under full scale, under the music (the clicks loudest). The levels used are in `kit/assemble.py`.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a two-line opening about the problem (short, with a turn), then three to five chapters, each a title line (one or two short lines) and one product moment (what a user asks or does and what comes back), then the name, one end line and the web address. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: the move, the words, the card it shows, the glow colour, the length, the sound. Save it as `storyboard.md`.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Cards.** Redraw my screenshots as clean light cards in code (the `.card` class and `badge()` in `kit/tg.js`), one per product moment.
5. **Sheet.** Render one frame per shot with `kit/cap.py <move> <seconds> <dir> <frame>`, number them, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `dawn`, `wave`, `iso`, `ask`, `meter`, `approve`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`), then add the effects.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do let every title rise in word by word on the wave, from below its line.
- Do change the glow's colour to mark a new chapter, and keep it soft and low.
- Do show one product moment at a time on white cards with thin warm grey edges.
- Do type the real request and press a real button with the cursor.
- Do open dark and busy, then break into the calm white page.
- Do leave every scene by softening and lifting away.
- Don't cut hard between scenes.
- Don't use bold type or coloured titles. Titles are near black and regular.
- Don't fill the page with gradients or patterns. The glow stays at the bottom.
- Don't put more than one card or idea on screen at once after the opening.
- Don't copy the example's finance helpers, invoices, words or name. Copy the look.

## Style values

```yaml
style: Tide Glow
format: 16:9
stage: { bg: "#F2F2ED", glow: soft clouds rising from the bottom edge, opening: night sky "#15233A" to "#3A6EA3" }
colour:
  glow: { sky: "#AECBE9", lilac: "#B39DDD", peach: "#F5C0AA", amber-edge: "#EFB66A" }   # one per chapter
  ink: "#141414"
  card: { fill: "#FCFCFA", edge: "#E3E3DD", radius: 16-20px, shadow: soft }
  accents: small app badges, one green tick "#2F9E6E", one red figure
type:
  titles: { font: Inter Tight, weight: 400, size: 125px at 1080p, spacing: -0.03em }
  side-titles: { font: Inter Tight, weight: 400, size: 85px at 1080p, left aligned }
  ui: { font: Inter, weights: [400, 500], size: 16-40px at 1080p }
motion:
  word-wave: { rise: 0.6em from below, clipped, time: 0.3s, step: 0.085s, ease: out }
  title-out: { grey + blur + fade, time: 0.3s }
  card-in: { fade + 10-12px rise, time: 0.3s }
  typing: 22-24 letters a second, thin caret
  press: { dip: 0.9, time: 0.1-0.2s }
  counter: { gauge or number eases 0.5-0.9s, ease in-out }
  scene-change: soften, lift and cross-fade, 0.27s. No hard cuts
pacing: { opening: 6-9s dark, then title 2-3s, product moment 6-10s, total: 25-75s }
sound:
  music: { soft electronic pulse, 100-125 bpm, no vocals }
  sfx: [notification ping, soft whoosh, typing ticks, button click, small pop, end chime]
  per-minute: 80-95
  master: { loudness: -16 LUFS, true-peak: -1.5dB }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/tide-glow/) again and compare: every move in your video matches its clip there.
- Every title rises in word by word, and settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- The glow stays at the bottom, soft, and changes colour only at a chapter break.
- Only one card or idea is on screen at a time after the opening.
- Card text reads at phone size.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
