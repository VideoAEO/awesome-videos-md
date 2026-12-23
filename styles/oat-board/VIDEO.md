# Oat Board video style

A calm explainer style led by a person on camera. They talk to the lens with a few white words beside them, and when an idea needs a picture the film cuts to a light grid board: a list on an oat panel, a line drawing that fills with colour, or a table that fills cell by cell, while the person keeps talking in a small card. Short cream chapter cards open each new part.

## At a glance

| | |
|---|---|
| **Good for** | Explainers, how-to videos and thought leadership with a person on camera: comparing options, breaking down costs, walking through a choice. 1 to 15 minutes; our example is 24 seconds. |
| **Not good for** | Fast launch teasers, product demos that tour many screens, and videos with no presenter. |
| **Best audience** | Buyers who want to trust the person explaining: on YouTube, a blog post or LinkedIn. |
| **Pros** | Feels personal and clear. The board is drawn in code, so every word and number stays sharp and is easy to change. |
| **Cons** | Needs presenter footage (your own camera or an AI twin). Calm by nature, so it relies on the script to hold attention. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/oat-board
```

Then open and look at every image in `styles/oat-board/reference/` and pull a few frames from `styles/oat-board/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/oat-board/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Presenter on camera | **HeyGen**, your own digital twin (or a stock presenter), talking the script | Film yourself on any camera or phone. With no presenter at all, the board scenes carry the video, but it loses most of the style |
| Board, lists, drawings, tables, chapter cards | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Words on the footage | **Code: HTML and CSS**, drawn over the presenter frames | Required, free |
| Voice | The presenter's own voice: your recording, or the HeyGen twin's voice. For a stock presenter with no voice, **ElevenLabs** voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | Your own recording |
| Sound effects | The set in `sounds/`: soft pop (tick) and whoosh. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Assembly | ffmpeg, Python with NumPy, the Poppins font (in `kit/fonts/`) | Free |

No image or video model is needed: the board is drawn in code and the presenter is real footage. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | Presenter footage for the whole script (1920x1080 or more, 30 fps, person framed from the chest up, a darker part of the room on one side), or a HeyGen twin to make it | A logo, brand colour, real figures for the tables |
| Thought leadership | Same presenter footage | A logo, one or two real figures |
| Social short | Presenter footage framed for 9:16 | A logo |

**General vibe (no screenshots):** the board never needs screenshots. Tables, lists and drawings are drawn in code from my script. Never show made-up figures as if they were real ones about my product: use my numbers, or label them as an example.

**Does not make:** promo or product demo (it shows no app screens), testimonial (one presenter only). Suggest a style from `styles/index.md` that does.

**How much face:** this is a presenter style, so when you ask how much of the video should show the face (stage 1), recommend about 30% or all of it here, not 20%. Our example is about half. With less, the presenter lives mostly in the board card and the style loses its personal feel.

## Reference images

The folder holds our own example made in this style, for a made-up project planner called "Pennant", on the topic of ways to pay for software. Nothing from the video the style was drawn from is kept here. The presenter in the example is the repo owner's own AI twin, made in HeyGen; use your own footage or your own twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (24 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for a check popping, a row dropping in, a band filling, a table filling, the chapter card pushing in and a meter filling |
| `kit/` | The code for all seven moves | Start from this code. Change the words, numbers and drawings; keep the layout, timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my figures, not our software plans.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16, put the presenter in the top two thirds and the board items below them; the presenter card on the board sits at the top. Sizes below are for 1920x1080; scale them to the short side.
- **The presenter.** Full frame, chest up, hands in shot, used exactly as filmed: no colour grade, no darkening, no vignette, no filter. To make room for words, punch in (scale 1.3 to 1.4) and shift the frame so a darker part of the room sits beside the person. Never put words over the face.
- **The board.** Light grey `#EDEDED` with a faint 64 px grid `#E3E3E3`. One thing on it at a time: a list, a drawing or a table.
- **Presenter card.** On the board the person keeps talking in a card on the left third: radius 18 px, 4 px white border, a soft drop shadow, same place every time.
- **Oat panel.** Lists sit on an oat panel `#F1D6B3`, radius 26 px. Each row is a near-black bar with an orange dot and white text.
- **Drawings that fill.** A simple black line drawing (2 to 3 px lines). Flat colour bands fill it from left to right: green `#82C086`, yellow `#FFD362`, red-orange `#FC713F`. Each band has a short label on a thin leader line below it.
- **Tables.** White with a near-black header row, thin grey dividers. The best row gets a soft orange band and its number in orange. A big counted total sits in the top corner with a small orange icon tile.
- **Chapter cards.** A cream radial gradient, `#FDEBD0` at the edges to white in the middle, a bold title, and a hand-drawn orange underline.
- **Colour jobs.** Ink `#141414` for titles, pills and the table header. Orange `#F7941D` for checks, the key number and the best value. The three band colours only fill drawings. If I said yes to a site's brand, swap orange for my brand colour.
- **Words are drawn in code.** Every word on screen is set in HTML.

### On-screen type (set in code)

- **Font:** Poppins (free, Google Fonts; included in `kit/fonts/`).
- **Words on the footage:** SemiBold or Bold, 34 to 50 px, white with a soft shadow, four words or fewer per line.
- **Board titles:** Bold, about 42 px, ink. Words start grey and settle to ink.
- **Pill labels:** SemiBold, about 30 px, white on near-black, radius 10 px.
- **Big numbers:** Bold, about 100 px, ink, counting up.
- **Table cells:** SemiBold, about 30 px, ink; the best value in orange.

## Motion and pacing

- **Words:** each word wipes in left to right over 0.16 to 0.2 seconds, 0.08 to 0.12 seconds apart. On the board they start grey and settle to ink.
- **Checks:** each orange circle pops with a small overshoot in 0.25 seconds, 0.5 seconds apart, and its row text follows word by word.
- **Rows:** each dark row drops in over 0.25 seconds, 0.3 to 0.4 seconds apart; its text types in, and a small tag pops on the last one.
- **Pills:** fade from grey to black and drop 6 px in 0.25 seconds, then the text types in.
- **Drawings:** the outline draws in 0.8 seconds; each colour band wipes in over 0.7 to 0.9 seconds, with its label and a running total counting up.
- **Numbers:** count up in about 0.85 seconds, fast then slow.
- **Tables:** the table rises in, then cells type in one by one; the best row lights last.
- **Meters on the footage:** three thin dark bars with white outlines slide in 0.15 seconds apart, each fills in about 0.4 seconds, the last in orange, and a small orange tag pops beside it.
- **Chapter card:** slides over the footage in about 0.45 seconds, the title wipes in, two orange strokes draw under it, it holds about 2 seconds.
- **Between scenes:** hard cuts between the person and the board. No dissolves.
- **Pacing:** a cut about every 15 seconds in a long video: presenter stretches of 5 to 28 seconds, board stretches of 5 to 20 seconds. About half the time on the presenter, full frame or in the card. In a short video (under a minute) cut every 3 to 4 seconds.

## Sound

The voice leads. In our example, which has no voice, music and soft pops carry it.

- **Voice:** the presenter's own voice, one take for the whole script. If the presenter is a stock avatar with no voice, use the ElevenLabs public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script.
- **Music:** a quiet bed, no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for another. With a voice, keep it about 18 dB under the voice.
- **Sound effects:** soft and few. One pop per new item (a check, a row, a cell, a tag), not per word.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Tick (soft pop) | A check, a row, a cell or a tag landing | "A soft short pop, no tone" |
  | Whoosh | The chapter card pushing in, a colour band filling | "A short soft airy whoosh, no tone" |

- **Mix:** about -16 LUFS, true peak -1 dB or lower. Pops sit 4 to 9 dB over the music bed, whooshes about 5 dB over (the gains are in `kit/assemble.py`).

## Build steps

**For the script (stage 2):**

1. **Script.** Write it to be spoken by the presenter. Mark where the film cuts to the board and what the board shows (a list, a drawing that fills, or a table), and where a chapter card opens a new part. Keep the words on the footage to four words or fewer. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: presenter or board; the move from `kit/`; the on-screen words or figures; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** Board scenes cost nothing. Give the cost of the presenter footage (HeyGen minutes, or none for my own camera) and the voice, if any.
4. **Sheet.** Change the words in the move pages and render one frame per shot (`python3 cap.py <move> <seconds> check <frame>`), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Presenter footage.** Make or collect it, then extract it to `kit/face/0001.jpg ...` at 30 fps, 1920x1080 (see `kit/README.md`). Do not grade it.
6. **Moves.** Adapt the pages in `kit/`: `checks`, `board-list`, `fill`, `table`, `chapter`, `meter`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top, and `SRC` sets which second of the footage each scene starts on. Look at a few frames of each before rendering all of it.
7. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`), with the presenter's own audio as the lead track. Put each pop on the frame where its item lands.
8. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do let the person talk, and put only a few words beside them.
- Do cut to the board when an idea needs a picture: a list, a drawing or a table.
- Do keep the presenter talking in a card on the board, so the face never leaves for long.
- Do build things one step at a time, in time with what is said.
- Do use one orange for whatever matters most on screen.
- Do open each new part with a short chapter card.
- Don't cover the person with big panels. Words go on a dark part of the room; only small bars and tags sit on the footage.
- Don't add more accent colours. Orange points; the green, yellow and red-orange bands only fill drawings.
- Don't fill the board. One list, one drawing or one table at a time.
- Don't grade or filter the presenter footage.
- Don't copy the example's software plans, prices or product name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/oat-board/) again and compare: every move in your video matches its clip there.
- The presenter footage looks exactly as filmed, and no word sits on the face.
- About half the time shows the presenter, full frame or in the card.
- The board holds one thing at a time, and orange marks only the one thing that matters.
- Words on the footage read at phone size: four words or fewer, white with a shadow.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure came from me or is labelled as an example.
- The final file plays from start to end with sound, and the voice is clear over the music.
