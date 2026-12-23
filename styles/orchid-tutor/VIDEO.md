# Orchid Tutor video style

A teaching style led by a presenter. A person talks to camera in a bright room while the caption builds under them word by word, and every few seconds the film cuts away to frosted glass tiles on soft lilac, sky, dusk and fog gradients: three tiles where one wins, a prompt box that types out a job, a turning drum of chapters, a checklist that lights up. One teal marks the winner. Hard cuts, quick cutaways, a friendly round sans.

## At a glance

| | |
|---|---|
| **Good for** | Tutorials and explainers where one person teaches: AI tools, workflows, frameworks. 5 to 20 minute YouTube videos, or short cuts from them. |
| **Not good for** | Short product launches and dark, dramatic brands. |
| **Best audience** | People learning a skill on YouTube, LinkedIn or a course page. |
| **Pros** | Feels like a friendly class. Quick cutaways keep attention, and every tile, caption and prompt box is drawn in code, so text stays sharp. |
| **Cons** | Works best with a presenter on camera, which needs your own footage or an AI avatar tool such as HeyGen. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/orchid-tutor
```

Then open and look at every image in `styles/orchid-tutor/reference/` and pull a few frames from `styles/orchid-tutor/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/orchid-tutor/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the font, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). This style has a presenter, so ask how much of the video should show the face (about 30%, about 50% recommended, about 70%, or all of it), saying each choice's rough HeyGen cost. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Presenter on camera | **Your own talking-head footage**, or **HeyGen** (your digital twin or a stock presenter) | No face: the glass scenes and captions carry the video, with the voice over them |
| Captions, glass tiles, prompt box, chapter drum | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Voice | **Your own recorded voice**, or **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | Record it yourself for free. Claude gets word timings with Whisper |
| Music and sound effects | A soft public-domain (CC0) music bed, a swish on each cutaway and a click on typing. This folder ships none; the CC0 whoosh and tick in `styles/cinder-glass/sounds/` fit | Optional: voice only also works |
| Assembly | ffmpeg, Python, the font in `kit/fonts/` (Figtree) | Free |

No image or video model is needed. Only Claude and the free tools are required; HeyGen and ElevenLabs are optional paid extras. Setup and costs are in `tools.md`.

## Presenter

This style has a presenter, on screen about half the time. Ask at stage 1 how much of the video should show the face: about 30%, about 50% (recommended), about 70%, or all of it, with each choice's rough HeyGen cost if I use HeyGen (my own footage costs nothing). Only render the presenter stretches in HeyGen, not the cutaways. Use the footage exactly as filmed: no colour grade, no darkening, no vignette. Pick stretches where the presenter talks and moves their hands. Keep every caption and pill clear of the face: captions along the bottom, stat pills and side words on empty wall beside the head. If the room is bright, set captions in dark ink (`#1B1438`); if it is dark, in white.

## Video type and assets

**Types:** explainer, thought leadership, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The script or topic and the three to five steps to teach. A talking-head clip if I want a face | A logo, one or two screenshots, real figures |
| Thought leadership | The argument in three to five steps, a talking-head clip | Real figures with their source |
| Product demo | Product name, a logo, three to six screenshots of the flow (1600 px wide or more), a talking-head clip | Brand colours, real figures |
| Social short | One idea, one number, a talking-head clip, 9:16 | A logo |

**General vibe (no screenshots):** an explainer, thought leadership or social short can use the prompt box and glass tiles with a made-up job in them. Never show made-up figures as if they were real ones about my product. A product demo always needs my real screens; redraw them as frosted windows in code so the text stays sharp.

**Does not make:** promo or testimonial (it teaches, it does not sell). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up agent called "Tallyo" that writes the Friday numbers report. The presenter is a HeyGen digital twin clip of the VideoAEO founder, used as filmed; it is there to show the look, not for reuse. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, silent on purpose) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moves caught halfway | The target for a caption building, a stat pill counting, tiles splitting, a prompt typing, the drum turning and a bead of light running to a tile |
| `kit/` | The code for all seven moves | Start from this code. Change the words, icons and steps; keep the colours, timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my product, not our report agent.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack tiles top to bottom, put the caption above the chin line and the stat pill under the face. Sizes below are for 1920x1080; scale them to the short side.
- **Presenter.** A bright, natural room, as filmed, about half of the video. Two framings: wide, and a hard punch-in about 1.2x closer.
- **Stages.** Four soft gradients, each with a slow drifting band of light:
  - lilac `#653C8C` to `#9E84B6` (tiles),
  - sky `#1E9BEF` to `#52C4EF` to `#B6E3FA` (the prompt box),
  - dusk `#583679` to `#55B4CD` (the checklist),
  - fog `#FDFBF7` with a soft lilac bloom (titles and the chapter drum).
- **Glass.** Every tile, pill and box is frosted glass: white at 10 to 35% over a backdrop blur, a bright edge of white at 55%, 18 to 32 px corners, a soft shadow. Never a flat card.
- **Teal.** `#2EE6D6` is the only accent: the winning tile, the current chapter, the clock icon, the "Runs weekly" chip. Once per scene. A blue scalloped sticker `#2FA8F5` with a white check marks a done item. If I said yes to a site's brand, swap teal for my brand colour and keep everything else soft.
- **Icons.** Thin white line icons inside the tiles, one idea each.
- **Words are drawn in code.** Every word on screen is set in HTML.

### On-screen type (set in code)

- **Font:** Figtree for everything (free, Open Font License, included in `kit/fonts/`).
- **Captions on the presenter:** Bold, about 55 px, word by word, one line at a time at the bottom centre.
- **Side words after a punch-in:** SemiBold, about 75 px, two or three words beside the head.
- **Titles on the fog stage:** Bold, about 60 px, left-aligned, word by word.
- **Tile labels:** SemiBold, about 38 px, under each tile.
- **Prompt text:** Medium, about 33 px, typed with a caret.

## Motion and pacing

- **Captions:** a new word every 0.08 to 0.11 seconds, landing soft and pale, turning full colour about 0.15 seconds later. The next line replaces the last; nothing scrolls. A slow push-in of about 3% runs under the shot.
- **Punch-in:** a hard cut mid-sentence from wide to about 1.2x closer, to stress a phrase. Then a glass pill rises from a blur beside the shoulder in about 0.45 seconds and its number counts up in about 1 second, fast then slow. Make sure the pushed-in frame still fills the screen edge to edge.
- **Tiles:** one blurred tile at the centre splits into three in about 0.6 seconds; dashed lines draw between them in about 0.35 seconds; labels build word by word; the last tile fills teal and a sticker pops with a small overshoot.
- **Prompt box:** a thin caret line at the centre grows into a box in under 1 second; the toolbar (an agent tag, a Run button) fades in; the text types at about 45 characters a second and the box grows a line at a time; a teal chip pops at the end.
- **Chapter drum:** the heading builds word by word, top left; five frosted bars sit on a drum that turns one step in about 0.9 seconds; the current chapter lifts toward the camera and turns teal while the others fall out of focus.
- **Checklist:** a glass note drops dashed lines to three dim tiles; a bead of light runs down each line in about 0.35 seconds, 0.2 seconds apart, and lights its tile; stickers pop 0.25 seconds apart.
- **Between scenes:** hard cuts. No dissolves, no wipes.
- **Pacing:** a cut about every 2.7 seconds. The presenter holds 2 to 10 seconds; cutaways run 1 to 6 seconds, even one second is fine. About half the time is on the presenter.

## Sound

- **Voice (required):** leads the whole video. My own recording is best. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Direct it as friendly and quick, like a good teacher.
- **Music (optional):** a soft, bright CC0 bed, about 18 dB under the voice.
- **Effects (optional):** one soft swish on each cutaway and a quiet click on typing and on tiles landing, 10 to 18 dB over the music. Never on every word.
- **Mix:** about -14 LUFS, true peak -1 dB or lower (`kit/assemble.py` does this when you pass the voice and music files).

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a hook from the presenter with one number, a short "here is what you will learn", then each step told by the presenter and shown in a cutaway, one idea per cutaway, then a short close. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: presenter wide, presenter punch-in, or which stage; the move from `kit/`; the words on screen; the spoken line; the length. Save it as `storyboard.md`.
3. **Cost check.** This style needs no credits, except HeyGen for the face and ElevenLabs for the voice if I use them. Say so, and give those costs.
4. **Sheet.** Change the words in the move pages and render one frame per shot (`python3 cap.py <move> <seconds> check <frame>`), numbered, with three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

5. **Presenter frames.** Cut each presenter stretch from my clip and save it as JPEG frames at 30 fps into `kit/face/<name>/` (see `kit/README.md`). Use it as filmed.
6. **Moves.** Adapt the pages in `kit/`: `caption`, `punch`, `trio`, `prompt`, `deck`, `checks`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few frames of each before rendering all of it.
7. **Voice** in one take with word timings. Fit the caption words and each move's timings to the voice.
8. **Render and join** with `cap.py` and `assemble.py`, passing the voice and, if used, the music.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do cut away from the presenter every few seconds, even for one second.
- Do build captions word by word, one line at a time.
- Do use a hard punch-in cut to stress a phrase, then put a pill or two words beside the head.
- Do keep every graphic frosted glass on a soft gradient, with one teal winner.
- Do grow boxes from a thin line and type text with a caret.
- Do leave the presenter footage as filmed.
- Don't put a filter or grade over the presenter.
- Don't cover the face with captions, pills or side words.
- Don't crowd a cutaway. Three tiles or one box is enough.
- Don't add a second accent colour. Teal is the only one.
- Don't use sharp, flat cards. Every tile is glass with a bright edge.
- Don't copy the example's report agent, words or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/orchid-tutor/) again and compare: every move in your video matches its clip there.
- No caption, pill or word covers the presenter's face, and the footage has no filter on it.
- Every punch-in frame fills the screen: no black strip at any edge.
- Teal appears once per scene, on the one thing that matters.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- The caption words land with the voice.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with the voice at about -14 LUFS.
