# Clay Paper video style

A calm explainer led by a presenter. A person talks to camera in a bright, natural room, and the film cuts to warm paper whenever a step needs a picture: thin-line diagrams with one sage diamond, lists that sort themselves, and a serif chapter title. Product windows sit on a dusty mint stage, shown whole and then pushed in on the one control being talked about. One clay colour marks the thing that matters. It is voice only: no music, no sound effects.

## At a glance

| | |
|---|---|
| **Good for** | Explaining how a product, setting or process works: AI tools, safety checks, workflows. 3 to 10 minute YouTube explainers and help-centre videos. |
| **Not good for** | Loud launch promos, bold neon brands and fast social cuts. |
| **Best audience** | Customers and evaluators who want to understand how something works, on YouTube, a docs page or a launch post. |
| **Pros** | Calm and trustworthy. Diagrams build on the words, so hard ideas are easy to follow, and everything but the face is drawn in code. |
| **Cons** | Slow on purpose and voice-led, so it needs a clear script. Works best with a presenter on camera. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/clay-paper
```

Then open and look at every image in `styles/clay-paper/reference/` and pull a few frames from `styles/clay-paper/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/clay-paper/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Presenter on camera | **Your own talking-head footage**, or **HeyGen** (your digital twin or a stock presenter) | No face: the paper and mint scenes carry the video, with the voice over them |
| Diagrams, lists, titles, cards and app windows | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Voice | **Your own recorded voice** (the style is voice-led), or **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | Required: record it yourself for free. Claude gets word timings with Whisper |
| Sound effects and music | None. The style is the voice alone, with quiet pauses | Nothing to add |
| Assembly | ffmpeg, Python with OpenCV, the fonts in `kit/fonts/` (Source Serif 4, DM Sans, JetBrains Mono) | Free |

No image or video model is needed. Only Claude and the free tools are required; HeyGen is an optional paid extra for the face. Setup and costs are in `tools.md`.

## Presenter

This style has a presenter. Ask at stage 1 how much of the video should show the face: about 10%, about 20% (recommended), about 30%, or all of it, with each choice's rough HeyGen cost if I use HeyGen (my own footage costs nothing). Use the footage exactly as filmed: no colour grade, no darkening, no vignette. Pick stretches where the presenter talks and moves their hands. Keep every card and pill clear of the face: stat cards at the side, step pills along the bottom.

## Video type and assets

**Types:** explainer, product demo, thought leadership.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The script or topic and the three to six steps to explain. A talking-head clip if I want a face | A logo, one or two screenshots, real figures |
| Product demo | Product name, a logo, three to six screenshots of the flow (1600 px wide or more), a talking-head clip | Brand colours, real figures |
| Thought leadership | The argument in three to five steps, a talking-head clip | Real figures with their source |

**General vibe (no screenshots):** an explainer or thought-leadership video can use one simple made-up settings window in the mint scenes. Never show made-up figures as if they were real ones about my product. A product demo always needs my real screens; redraw them as clean windows in code so the text stays sharp while the camera pushes in.

**Does not make:** promo or social short (too calm and too slow), testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up inbox agent called "Wrenly". The presenter is a HeyGen digital twin. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (24 s, 16:9, silent on purpose) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for a number counting, title words coming up, a switch about to flip, a flow branching, a row moving to the tray and pills building |
| `kit/` | The code for all seven moves | Start from this code. Change the words, steps and windows; keep the colours, timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my product, not our inbox agent.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, run flows top to bottom, stack list rows full width and put stat cards under the face. Sizes below are for 1920x1080; scale them to the short side.
- **Presenter.** A bright, natural room, presenter near the middle, as filmed. About 60% of a real video.
- **Paper.** Warm off-white `#F3F1EB` for diagrams, lists and titles. Boxes are pale chips `#E5E1D9` with 6 px corners; lines are thin ink `#1F1E1D`, 1.6 px at 720p, with small filled arrow heads.
- **The diamond.** One soft sage `#CCD1BC` diamond for the decision step in a flow, with its label inside. Checks and dots are dark sage `#7E8C68`.
- **Mint.** Product windows sit on dusty mint `#B8CCC4` with pale contour lines. Windows are warm white `#F8F6F1`, 10 px corners, a soft shadow.
- **Clay.** `#D57656` is the only strong colour: the number, the risky item, the setting being changed. Once per scene. If I said yes to a site's brand, swap clay for my brand colour and keep everything else quiet.
- **Words are drawn in code.** Every word on screen is set in HTML.

### On-screen type (set in code)

- **Titles:** Source Serif 4 Regular, about 87 px, ink, sentence case. Never bold. A small clay chapter number in JetBrains Mono above.
- **Big numbers:** Source Serif 4 Regular, about 70 px, on a white card.
- **Labels, rows and pills:** DM Sans Medium, about 28 px.
- **Anything that looks like software** (status words, settings, small notes): JetBrains Mono, 17 to 25 px, muted grey `#8A8780`.
- All three fonts are free (Open Font License) and included in `kit/fonts/`.

## Motion and pacing

- **Nothing bounces, spins or slides in from off screen.** Things fade up from a soft blur, lines draw, the camera pushes in once.
- **Title words:** each comes up from pale grey to ink in about 0.3 seconds, 0.12 seconds apart, then a thin rule draws under the title.
- **Stat card:** fades up beside the presenter in about 0.35 seconds; its clay bar fills and the number counts in about 0.6 seconds, fast then slow.
- **Flow:** one box fades in; an arrow draws in about 0.35 seconds with a small label; the diamond fades up and grows from 85% in about 0.35 seconds; the line branches; the box being talked about turns clay. Each piece lands on the word that names it.
- **Lists:** rows fade in 0.17 seconds apart; each gets a check or a cross, 0.15 seconds apart; the odd one lifts out and moves aside.
- **Windows:** shown whole for about half a second, then the camera pushes in on one part in about 0.7 seconds (ease in and out). One control changes; a small mono note confirms it.
- **Pills over the presenter:** fade up in about 0.15 seconds, one every 0.6 seconds, along the bottom.
- **Between scenes:** a soft focus dissolve, about 0.2 seconds. No hard cuts into graphics.
- **Pacing:** the presenter holds 6 to 20 seconds at a time; a diagram scene can run 30 to 45 seconds, because it builds with the words; chapter titles hold about 3 seconds. A cut about every 15 seconds.

## Sound

The voice is the whole soundtrack.

- **Voice (required):** one take for the whole script, close and clean. My own recording is best. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as calm and clear, like explaining to a colleague.
- **Pauses:** leave the gaps between sentences quiet. Do not fill them.
- **Music and sound effects:** none. That quiet is part of the style.
- **Mix:** about -16 LUFS, true peak -1.5 dB or lower (`kit/assemble.py` does this when you pass the voice file).

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a short hook from the presenter with one number, a chapter title, then each step told by the presenter and shown on paper or in a window, one idea per scene, then a short close. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: presenter, paper or mint; the move from `kit/`; the words on screen; the spoken line; the length. Save it as `storyboard.md`.
3. **Cost check.** This style needs no credits, except HeyGen for the face and ElevenLabs for the voice if I use them. Say so, and give those costs.
4. **Sheet.** Change the words in the move pages and render one frame per shot (`python3 cap.py <move> <seconds> check <frame>`), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Presenter frames.** Cut each presenter stretch from my clip and save it as JPEG frames at 30 fps into `kit/face/<name>/` (see `kit/README.md`). Use it as filmed.
6. **Moves.** Adapt the pages in `kit/`: `stat`, `chips`, `title`, `composer`, `flow`, `sort`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Redraw my screenshots as a clean window inside `composer.html`. Look at a few frames of each before rendering all of it.
7. **Voice** in one take with word timings. Fit each move's timings to the words that name each piece.
8. **Render and join** with `cap.py` and `assemble.py`, passing the voice file.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do let the presenter carry the talk, and cut to paper when a step needs a picture.
- Do build every diagram one piece at a time, on the word that names it.
- Do use clay once per scene, for the one thing to look at.
- Do show a window whole first, then push in on the one control.
- Do use mono type for software and the serif only for titles.
- Do leave the presenter footage as filmed.
- Don't add a second bright colour. Grey, sage and clay are enough.
- Don't bounce, spin or slide things in.
- Don't fill a diagram before the voice gets there.
- Don't put music under the voice or effects on every step.
- Don't copy the example's inbox agent, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/clay-paper/) again and compare: every move in your video matches its clip there.
- No card or pill covers the presenter's face, and the footage has no filter on it.
- Clay appears once per scene, on the one thing that matters.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Every diagram piece lands on its word in the voice.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with the voice at about -16 LUFS.
