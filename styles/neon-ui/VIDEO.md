# Neon UI video style

A product promo where the product's own screens, buttons and logo glow on a near-black stage lit by one brand colour; screens build out of glowing pixel blocks as the camera pushes and scrolls through them. Made for promos and product demos of software, in 16:9 first. Everything is drawn in code from the person's screenshots, so no image tool is needed.

## At a glance

| | |
|---|---|
| **Good for** | Software promos, launch videos and product demos that show the product's real screens. Social shorts and tutorials in the general vibe. |
| **Not good for** | Thought leadership and testimonials. Anything without a product or screens to show. Non-software products. |
| **Best audience** | SaaS and app buyers: founders, product and marketing teams, tech-savvy users. Launch-day and landing-page audiences. |
| **Pros** | Makes a real product look premium. No image tool: everything is drawn in code around your screenshots. Smooth, flowing moves instead of hard cuts. |
| **Cons** | A promo or demo needs good screenshots (3 to 6, high resolution). Dark glowing look may clash with a light, playful brand. Ideas without screens are hard to show. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/neon-ui
```

Then open and look at every image in `styles/neon-ui/reference/` and pull a few frames from `styles/neon-ui/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/neon-ui/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|------------------------------|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Images | None needed. The stage, glow, frames, buttons, cursor and words are drawn in code (`kit/neon.py`); the pictures are my own screenshots | Not needed |
| Moving clips | Not needed. Every move is done in code | Not needed |
| Sound effects | The set in `sounds/`: click, tick, whoosh, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Archivo font | Free |

Only Claude and the free tools are required. ElevenLabs makes it sound better; a missing paid tool is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product screenshots: one per shot that shows the product, three to six in all, PNG or JPG, at least 1600 px wide (desktop) or 1080 px on the short side (mobile). A logo (SVG, or PNG with a transparent background) | The brand accent colour (otherwise taken from the site) |
| Product demo | A screenshot of every step shown, in order, same sizes as above; or a screen recording I can cut stills from. A logo | Same as promo |
| Social short | None in general vibe. To show my own product: two to three product screenshots, same sizes, and a logo. Laid out 9:16 as "Look" says | The accent colour; my screenshots and logo |
| Explainer (including tutorials) | None in general vibe. To show my own product: a screenshot of every step, same sizes as above | Logo; the accent colour |

**General vibe (no screenshots):** social short and explainer (including tutorials) can run with no screenshots. Every screen is then a generic, unbranded interface built in code (panels, buttons, bars, plain labels such as "Dashboard" or "Step 2") glowing in the style's look, built from pixel blocks like real screens. It must not copy any real product. A promo or product demo always needs my real screenshots and logo.

**Does not make:** thought leadership or testimonial. This style is built from screens; it has no way to picture an argument or a customer's face. Suggest a style from `styles/index.md` that does (Glass 3D for an explainer or thought leadership).

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words and a made-up app). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (17.7 s, 16:9, silent) | Watch it first. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move | Check every still and shot against them |
| `reference/frames/` | Four sample frames drawn with `kit/neon.py` | A starting point you can match in code |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. The style is made for 16:9, 1920x1080. For 9:16 (1080x1920), stack instead of placing side by side: words in the top third, the screen below them, filling about 85 percent of the width and cropped so the camera can scroll down it; the button and logo shots stay centred. For 4:5 (1080x1350), keep the 16:9 layouts but put words above the screen rather than beside it. Type sizes below are for 1920x1080; scale them with the short side.
- **Stage.** Pure black (`#000000`), no grain. One faint pool of light in the accent colour (`#001C3F` for blue) sits behind the subject on some shots, as if a light under the floor were shining up. Sometimes a wide, faint arc of light sits behind a screen's frame, like a horizon.
- **One colour of light.** Everything bright is a shade of the accent colour or white. The default accent is electric blue `#1C72DE` (pill fill `#0074CD`, pill label cyan `#30FBFF`, newest word lavender `#7DA5FC`, rim highlight `#E9F0FF`); if I said yes to a site's brand, its main colour replaces it everywhere. Nothing else is coloured, apart from what is inside my screenshots.
- **Glow on every edge.** Every card, button, ring and word has a wide soft halo (blur about 60 px at 1.5 to 2 times strength) plus a tight bright one (about 14 px). Rims are 4 to 5 px, white on the top edge fading to the accent colour at the bottom, like light catching the top of glass.
- **Subjects are the product, one at a time.** In each shot one of these, never two side by side:
  - *Glow card:* a dark rounded card (`#0A0C14`, corner radius about 36 px) with the glowing rim. Inside it: a prompt box with a blinking caret, or a small form.
  - *Screen:* one of my screenshots inside a glow card, facing the camera square on, with a thin address-bar strip above it and a band of light along the top edge that spills down both sides. Shown big, so its lower part runs off the bottom of the frame and the camera can scroll down it. Dark-mode screenshots suit the style best; if I only have light ones, dim them about 15 percent so they don't outshine the glow.
  - *Pill button:* a rounded button filled with an accent gradient (lighter at the top), glowing rim, label in a bright cyan tint of the accent with its own glow, about 160 px. Used for a call to action or a run of three verbs, hard-cut 0.5 s apart.
  - *Light ring:* a broken ring of light (about six arcs of different lengths, turning about 30 degrees a second) around one or two lines of words; the ring is bigger than the frame's height.
  - *Icon cluster:* three to six rounded dark tiles with the rim glow, each holding a simple white icon (a feature, not another company's logo), floating at slightly different depths.
  - *Cursor:* an arrow filled with an accent gradient (pale at the tip) and a soft glow, about 64 px, large when the camera is close; a white hand with a dark outline only for the last press.
  - *End card:* my logo mark appears big and glowing in the accent out of an LED dot-matrix flicker, shrinks and dims, turns small and white, then my name slides out beside it in accent glow and fades to white. Nothing else on screen.
- **Screens are mine.** Only use the screenshots I sent. Never invent a screen, use a stock interface, or show another company's product. The cards, buttons and icons around them are generic and drawn in code.

### On-screen type (set in code)

- **Font:** Archivo (free, Google Fonts), the closest free match to the style's wide Helvetica-style grotesk: Medium for words and buttons, SemiBold for the wordmark. If I said yes to a site's brand and its headline font is free, it replaces Archivo.
- **Case:** sentence case. No all-caps.
- **One accent word.** In each line one key word (or the last two or three) is in the accent glow colour; the rest is white `#F5F7FA`.
- **Sizes:** the opening line small, about 45 px, centred; a phrase on its own 96 to 112 px; a button label after the punch-in about 150 px; a caption beside a screen 64 px with its accent line at 88 px; a single punch word 160 to 200 px; small labels inside cards 28 to 34 px.
- **Few words at once.** One to six words on screen, never a full sentence across the frame. Captions sit beside a screen (left third), never on top of it.
- **Position:** phrases centred; captions left-aligned in the left third when a screen is on the right.

## Motion and pacing

- **Flowing, not cut.** A new idea about every 2 to 2.5 seconds, but most changes are moves, not hard cuts: the camera pushes into a button and the button becomes the next card; a screen builds out of glowing blocks; a ring closes around words. In 22 seconds the blue video has one hard cut into the prompt box, one punch-in on the button, and one run of three pill cuts 0.5 s apart on the music. Use hard cuts only on a strong beat.
- **How it is timed** (24 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0.0 to 1.75 s | LED dot-matrix flicker; one small centred line decodes word by word, holds, then erases word by word from the end |
  | 1.8 to 3.4 s | A small blue button fades in, drains to an outline, its label types out; hard punch-in about 4x; the cursor presses its corner |
  | 3.4 to 5.4 s | Cut to a glowing prompt box; a blue sweep crosses its tab; a request types in at about 40 characters a second; push into the send button, which flashes |
  | 5.4 to 8.0 s | Close on the top-left corner of a big glowing frame; the page builds through solid blue blocks; fast pull-back (about 0.1 s) to the whole frame; the lower part builds the same way |
  | 8.0 to 12.5 s | The prompt box floats over the page and types a second request, then blurs away; push in, fast scroll down; feature cards build through blue blocks |
  | 12.55 to 14.15 s | Three pill buttons, one word each, hard cuts 0.5 s apart; a white hand presses the third; an outline appears and the camera pulls back through a bigger card |
  | 14.15 to 16.0 s | Broken arcs of light sweep in and turn around one line; a second line arrives out of a blur |
  | 16.0 to 17.7 s | Icon tiles pop in and orbit right to left, far ones blurred |
  | 17.7 to 22.0 s | LED flicker clears to a big glowing logo mark; it shrinks to small and white; the name slides out in glow and turns white; hold |

- **Words:** each word decodes: a solid accent block, then scrambled glyphs, then the word in lavender, about 0.12 to 0.17 seconds apart, turning white as the next arrives. To leave, the line erases word by word from the end, about 0.07 s per word. In a prompt box the letters type in instead, at about 40 characters a second.
- **Cursor:** glides in on an ease-out curve, stops a beat on the target, presses (shrinks 10 percent for 3 frames) and the button pulses brighter at the same frame.
- **Screens:** build in section by section: solid accent-coloured blocks (irregular clumps of squares, about 25 to 35 px each) cover each section and clear in a random order, each block lasting about 0.15 s, over about 0.4 to 0.6 seconds per section, leaving the screen behind. Then the camera scrolls slowly down the page, and a glow card may float over it and away.
- **Camera:** always moving. A slow push of 5 to 10 percent across every shot, plus a slight drift. Between shots, push hard into the subject (about 0.4 seconds, with motion blur) to reveal the next.
- **Pops:** tiles, icons and buttons scale in from 0 to 108 to 100 percent in about 0.25 seconds.
- **Close:** the end card holds about 2 seconds, then fades to black.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, confident, upbeat library voice and tell me which. Direct it as a confident launch announcer talking to one person. Get word-level timings with it.
- **Music:** one upbeat electronic bed with a steady pulse, about 115 to 125 beats a minute, no vocals. Use `sounds/music.ogg` unless I ask for a new one. A promo leans on its music: keep it about 12 LU under the voice, ducked a little while the voice speaks, and land the big moves on its beat.
- **Sound effects:** use the set in `sounds/` (`click.ogg`, `tick.ogg`, `whoosh.ogg`, `hit.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Click | The cursor pressing a button | "A crisp short computer mouse click, dry, close" |
  | Tick | A key word landing, the first letter typed into a box, a tile popping in. Not on every word | "A tiny soft digital tick, very short, quiet" |
  | Whoosh | A camera push into the next shot, a screen building in | "A short airy whoosh, smooth, half a second" |
  | Hit | The one or two biggest moments: the first full screen and the logo | "A short, deep, muffled impact, punchy, no ring" |

  Put each effect's loudest point exactly on the frame where the word, press or move lands. Keep it to about four sound moments every 10 seconds, at least half a second apart; let the music carry the rest.
- **Mix:** voice normalised to about -16 LUFS. Click about 20 dB under the voice, tick about 24 dB under, whoosh about 18 dB under, hit about 12 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length at about 150 words a minute, in short lines that each match one shot: the problem in one line, the product doing it (one line per screen), the promise, the product's name. Every claim comes from my site or what I sent. Mark the accent word of each line in bold. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 2 to 2.5 seconds. Use the subjects under "Look" (glow card, screen, pill button, light ring, icon cluster, end card); no subject more than twice in a row, and at least half the shots show one of my screens. For each shot write: the voice line, which of my screenshots it uses, the on-screen words, the move into it and the camera move, and which sound lands where. Check every screen shot has a screenshot. Save it as `storyboard.md`.
3. **Cost check.** Everything is drawn in code, so the only paid step is the ElevenLabs voice (a few hundred characters). Tell me the cost, or that it is free if I am recording the voice.
4. **Stills.** Draw one frame per shot in code at the video's size with `kit/neon.py` (`stage`, `glow_card`, `perspective`, `place`, `pill_button`, `cursor`, `light_ring`, `words`, `vignette`; `kit/storyboard.py` shows all four kinds of shot). Put my screenshot inside each screen's glow card. Compare each frame with `examples/keyframes/` and `examples/keyframes/`: the stage must stay near-black, the glow must be visible on every edge, and only one colour of light may appear.
5. **Sheet.** Put the stills on one sheet, numbered, with the voice line, the move and the sound under each, and three or four frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and each word lands, and nudge shot starts onto the nearest beat of the music.
7. **Frames.** Write a script that draws every frame at 30 fps from the same functions, animating the numbers in each function over time: words revealed in time with the voice, cursor position and press, the pixel-block reveal and page scroll, camera push (scale and offset of the whole frame), glow strength pulsing on a press. Add motion blur on the fast pushes (average 3 to 5 sub-frames). Grain changes every frame.
8. **Check frames.** Before the full render, render single frames at the busiest moments and check them against "On-screen type" and `examples/keyframes/`. Fix any text that is cut off, overlaps a screen or a ring, or is too small to read on a phone.
9. **Sound.** Place the effects from `sounds/` on the press, word and move times, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage near-black and lit by one colour only.
- Do put a glow and a bright top rim on every card, button, ring and word.
- Do show my real screens facing the camera inside a glowing frame, building in from pixel blocks.
- Do move from shot to shot with camera pushes and match moves, not a run of hard cuts.
- Do keep the camera moving in every shot.
- Don't copy anyone's content. Copy the look.
- Don't invent a screen, use a stock interface, or show another company's product or logo.
- Don't show a screen without its glowing frame, turn it on an angle, or put two subjects side by side.
- Don't use more than one accent colour, or a light background.
- Don't put a sound on every word.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/neon-ui/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `examples/keyframes/` (dark stage, one colour of light, glowing rims), without any of their brands, screens or words.
- Every screen shown is one of my screenshots, readable, and in a glowing frame.
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- No shot holds a still frame; something moves in every shot.
- No text is cut off, covered by a screen or ring, or too small to read on a phone at the video's size.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
