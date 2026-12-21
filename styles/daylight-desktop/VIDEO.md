# Daylight Desktop video style

A bright, calm software promo that alternates two shots all the way through: an off-white page where one short line writes itself in near-black, and the product's own light-mode screen floating on a soft painted wallpaper while a cursor clicks through it and the camera pushes in until a single button or line fills the frame. Made for launch promos and product demos of software, in 16:9 first. Only the wallpaper may come from an image tool; everything else is the person's screens and code.

## At a glance

| | |
|---|---|
| **Good for** | Feature launches, product promos and click-through demos of light-mode software, where the product's real screens do the talking. Tutorials and social shorts in the general vibe. |
| **Not good for** | Thought leadership and testimonials (no metaphors, no people). Dark-mode products, hardware, or anything with no screens. Loud, hype-heavy brands: the look is quiet on purpose. |
| **Best audience** | Knowledge workers and software buyers: product, operations and marketing teams, startups and productivity-tool users. Launch pages, product-hunt style launches, YouTube and LinkedIn. |
| **Pros** | Reads as calm, premium and trustworthy. The real product is the hero, sharp and readable. Cheap to make: one or two wallpapers are the only generated pictures, and the style still works with none. |
| **Cons** | A promo or demo needs good light-mode screenshots or screen recordings of every step. Little room for big visual ideas: if the product UI is plain, the video is plain. Long videos (over about 90 seconds) get repetitive. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/daylight-desktop
```

Then open and look at every image in `styles/daylight-desktop/reference/` and pull a few frames from `styles/daylight-desktop/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/daylight-desktop/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Screens | **My own screen recordings** of each step (best: the cursor and the screen really move), or my screenshots, light mode | For general-vibe videos only: generic, unbranded light-mode screens built in code |
| Wallpaper | **OpenArt** image model: one or two soft painted pictures (a blossom branch against a pale sky, warm abstract light, a hazy landscape), then blurred and grained in code. See "Look" | `kit/daylight.py` `wallpaper_code()`: blurred blobs of three or four warm colours with grain. Looks flatter and less like a real desktop |
| Type cards, pills, cursor, dock, camera moves | Code (`kit/daylight.py`) | Free |
| Sound effects | The set in `sounds/`: typing, click, pop, whoosh. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Inter font | Free |

Only Claude and the free tools are required. OpenArt makes the wallpaper look like a real desktop and ElevenLabs makes it sound better; a missing paid tool is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product screens: one per desktop shot, four to eight in all, as screen recordings (MP4 or MOV, at least 1920x1080) or screenshots (PNG, at least 1600 px wide), light mode. A logo (SVG, or PNG with a transparent background) | Icons of the tools it works with, for the dock shot; the brand accent colour |
| Product demo | A screen recording of the whole flow, or a screenshot of every step in order, same sizes. A logo | Same as promo |
| Explainer (including tutorials) | None in general vibe. To show my own product: a recording or screenshot of every step, same sizes | Logo; accent colour |
| Social short | None in general vibe. To show my own product: two or three screenshots or short recordings, same sizes, and a logo | Logo; accent colour |

**General vibe (no screenshots):** explainer (including tutorials) and social short can run with no screenshots. Every screen is then a generic, unbranded light-mode page built in code: a sidebar of grey lines, a bold page title, a short checklist or a few rows, a chat box. Labels stay plain ("Weekly planning", "Step 2", "Notes"). It must not copy any real product. A promo or product demo always needs my real screens and logo.

**Does not make:** thought leadership or testimonial. The look is a product on a desktop; it has no way to picture an argument or a customer. Suggest a style from `styles/index.md` that does (Glass 3D or Kinetic Swiss for thought leadership).

## Reference images

The folder holds an example made with this prompt (15.8 s, 16:9, general vibe: a made-up project app, no voice), its storyboard, the wallpapers and the code that drew it.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The example video | Watch it first. Pull a frame every fifth of a second around each move: the words landing on a type card, the page sliding away, the title typing in, a new task typing in, the push in to white, the tick, the status pill, the card dragged across the board, the end card |
| `examples/keyframes/` | Eight frames from it, one per scene | Check every still and shot against them |
| `examples/storyboard.jpg` | The storyboard sheet it was built from | The layout a storyboard in this style should have |
| `reference/stills/` | The two wallpapers, one per family, before blur and grain | The target for wallpaper colour and softness; give one or two to the image tool as a style reference |
| `reference/frames/` | Five finished frames: type card, window on wallpaper, push in to white, status pill, board | The quickest check of a frame you made |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

When you generate the wallpaper, give the image tool one or two of `reference/stills/` as a style reference for colour, softness and grain only.

Copy the look, not the content: the example's app, its name and its words are made up for the example. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. The style is made for 16:9, 1920x1080. For 9:16 (1080x1920): type cards keep the words centred at the same size, broken into two or three lines; desktop shots show the window at about 92 percent of the width, cropped to the part that matters, and the camera pushes in sooner and deeper, since a whole desktop window is too small to read on a phone. For 4:5 (1080x1350): the 16:9 layouts with the window at about 88 percent of the width and more wallpaper above and below. Type sizes below are for 1920x1080; scale them with the short side.
- **Two shots, taking turns.** The video swaps between a *type card* and a *desktop shot*, never two type cards in a row, and rarely more than two desktop shots in a row. Roughly 40 percent of the time is type cards.
- **Type card.** A flat off-white page, `#F7F7F5`, nothing else on it: no logo, no shapes, no grain. One short line, at most eight words, often split over two lines, centred, near-black `#111111`. A full sentence with a full stop ("It works with every tool you use."). The product's name may appear in the first card.
- **Desktop shot.** One of my screens as a window, square on to the camera (never tilted), about 78 percent of the frame width, rounded corners about 14 px, a soft grey shadow below it. Behind it, the *wallpaper*: a soft painted picture, slightly out of focus, with fine grain. Two families, one per video or alternating per section:
  - *Nature:* a pale sky blue `#9AC0E5` or a sage green `#6E9A86` with a blossom branch or a few leaves at one edge, blurred.
  - *Warm abstract:* big soft blobs of orange `#E86D2A`, amber `#F2B43C`, sage `#6FA58E` and sand `#D9C7AE`, like light through frosted glass.
  The wallpaper never carries words, and never has a hard edge or a person.
- **Push in to white (the signature move).** Every video has at least one. Often the camera pushes into the window until only part of the screen fills the frame: a checklist, a button row, a chat box, a page title. The screen's own white `#FFFFFF` then *is* the frame. These close-ups are where the product's words are read, so they must be crisp (from a big screenshot or recording, or rebuilt in code at full size). In the general vibe, draw the screen once at 3x for each state and crop it per frame with sub-pixel precision, as `kit/preview.py` does. Never redraw text at a new size every frame: it shimmers and hops between pixels as the camera moves.
- **Status pill.** At most two per video: a big white pill with a light grey outline `#D6D6D2` alone on the off-white page, grey words `#787878` such as "Working..." with a spinning swirl, then "Done" with a tick.
- **Dock.** Once per video at most: a frosted tray with a row of rounded app tiles on the warm wallpaper; the cursor lifts one or two tiles out and the tray closes up, leaving the product. Use my own icons or plain coloured tiles; never another company's logo unless I sent it and have the right to show it.
- **Cursor.** A black arrow with a thin white edge, about 34 px at 1920x1080, always visible in desktop shots, moving to what matters next.
- **Colour.** The video is black, white, off-white and grey; colour only comes from the wallpaper and from inside my screens. One accent colour may appear in small UI details (a ticked box, a send button, a highlighted line), taken from my brand, default blue `#2F80ED`. Nothing glows.
- **End card.** The off-white page with my logo mark, then my name sliding out beside it, small and centred. Before it, a run of one to three type cards with the closing line.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts), SemiBold for type cards, Medium for pills and labels. If I said yes to a site's brand and its headline font is a clean free sans, it replaces Inter.
- **Sizes:** type-card line 88 to 96 px (about 8.5 percent of the frame height); pill words about 92 px; small UI labels come from the screen itself, at whatever size the push-in makes them, never below 28 px on the final frame.
- **Case and tone:** sentence case, plain words, one idea per card. No bold accent words, no underlines, no colour in type cards.
- **Position:** type cards centred on the frame. Nothing is written over a desktop shot apart from what is inside the screen.

## Motion and pacing

- **Rhythm.** A new shot about every 2 to 2.5 seconds on average; type cards hold 1.5 to 2.5 seconds, desktop shots 3 to 7 seconds while something happens in them. In a 74 second promo expect about 34 shot changes, most of them quick moves, not plain cuts.
- **How a 60 to 75 second promo is timed** (a pacing model; the 15.8 s example in `examples/` is a short cut of the same pattern):

  | Time | What happens |
  |------|--------------|
  | 0 to 3 s | The product's name writes itself on the off-white page, word by word, the last word typing in |
  | 3 to 4.5 s | Type card: the promise in one line |
  | 4.5 to 12 s | Desktop shot on a nature wallpaper: the cursor heads for something; the camera pushes in to white; a press changes the screen; pull back as the page fills |
  | 12 to 16 s | Two status pills on the page, "working" then "done" |
  | 16 to 29 s | Type card; a deep push-in on a list: boxes tick, lines strike through, a comment pops up |
  | 29 to 48 s | Type card; desktop on a warm wallpaper: a menu opens, a new view builds itself, or a card is dragged to a new column |
  | 48 to 62 s | Type card; one more feature in a desktop shot, then the tools it works with as icons |
  | 62 to 67 s | Type card; the dock: tiles lift out until only the product is left |
  | 67 to 74 s | A run of short type cards with the closing line, then the logo end card |

- **Words on type cards:** each word appears whole, one at a time, about 0.12 to 0.25 seconds apart, no fade and no blur. The last word of the first card may type in letter by letter with a thin caret. In a chat box, letters type in with a caret.
- **Type card to desktop:** a hard cut, or the page slides away sideways in 4 to 6 frames with motion blur.
- **Camera in desktop shots:** pushes in and pulls out on an ease in-out over 0.5 to 0.8 seconds, toward the cursor or the thing being clicked, from the whole window to a single row (zoom about 2.5 to 3.5 times). Between two close-ups the camera may whip across the screen in 3 or 4 frames with motion blur. While holding, it drifts slowly (2 to 4 percent over the shot). Never a slow zoom on a still screen with nothing happening.
- **Cursor:** moves the way a calm person moves a mouse: a slightly curved path, fast at the start and settling at the end, never straight lines at constant speed. It rests about a third of a second before each click; on the click the pressed thing changes (greys, ticks, opens) on that same frame.
- **The screen is alive.** In every desktop shot something changes: text types in, a box ticks, a list builds line by line, a menu opens, a page scrolls. With recordings this is free; with screenshots, build the change in code from two or more screenshots (cross-fade only inside the area that changes, or rebuild that area in code).
- **Pills:** pop in from 92 to 100 percent in 0.2 seconds; the swirl spins; "Done" replaces "Working..." with a hard cut.
- **Close:** the end card holds about 2 seconds, then cut to black.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, warm library voice and tell me which. Direct it as a calm, friendly guide, not an announcer. Get word-level timings with it. The type cards show the key line of what the voice says at that moment, not every word. If I ask for a version with no voice, build it that way and let the type cards carry the whole message, as the example does.
- **Music:** one bright, upbeat bed with a steady pulse and a warm low end, about 100 to 120 beats a minute, no vocals. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 18 LU under the voice (about 10 LU louder if there is no voice), and cut shots on its beat where you can.
- **Sound effects:** use the set in `sounds/` (`typing.ogg`, `click.ogg`, `pop.ogg`, `whoosh.ogg`). Keep them small and close, like a real desk:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Typing | Letters typing into a title, a page or a chat box. Trim it to the length of the typing | "Light typing on a laptop keyboard, close, dry, a few seconds" |
  | Click | The cursor pressing a button, a box ticking | "A soft trackpad click, short, close, dry" |
  | Pop | A status pill, a comment or a page card appearing | "A tiny soft UI pop, short, friendly" |
  | Whoosh | A whip pan across the screen, a type card sliding away | "A short soft airy whoosh, under half a second" |

  Put each effect's loudest point exactly on the frame where the letter, press or move lands. About three to five sound moments every 10 seconds; type cards themselves get no sound, the music carries them.
- **No-voice mix** (as in the example): music peaking about 6 dB under full scale, each effect peaking about 25 to 27 dB under the music's peak, about one effect per scene change (nine in 15.8 seconds, plus two typing runs), then the full mix to -14 LUFS with a true peak of -1.5 dB. `kit/mix.py` does this.
- **Mix:** voice normalised to about -16 LUFS. Typing about 22 dB under the voice, click about 20 dB under, pop about 20 dB under, whoosh about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length at about 140 to 150 words a minute, in short lines. Pair each line with either a type card (the line's key words, at most eight) or a desktop shot (what the screen shows and what the cursor does). Order: the product's name, the promise, then one feature per desktop shot with a type card before it, then "works with" (dock or icons), then the closing line and the name. Every claim comes from my site or what I sent. Show me the script as plain text, with the type-card words marked, and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots. For each: type card or desktop shot; the words or the screen (which recording or screenshot, from what second); what the cursor does; the camera move (whole window, push to which part, whip); which sound lands where. Check every desktop shot has its screen. Save it as `storyboard.md`.
3. **Cost check.** The paid steps are one or two OpenArt wallpapers (about 10 to 45 credits each) and the ElevenLabs voice (a few hundred characters for 30 seconds). Tell me the total, or that it is free with the code wallpaper and my own voice.
4. **Wallpaper.** With OpenArt, make one or two 16:9 pictures at the largest size the model gives (at least 1920x1080): "soft painted photograph, [a blossom branch at the edge of a pale blue sky / warm abstract light in orange, amber and sage], shallow depth of field, gentle film grain, calm, no text, no people", with one or two of `reference/stills/` as the style reference. Then blur it a little in code (radius about 6 px at 1920 wide) and add grain. Without OpenArt, use `wallpaper_code()`. Compare with `reference/stills/` and `reference/frames/02.jpg` and `05.jpg`: soft, painterly, never busy.
5. **Stills.** Draw one frame per shot in code at the video's size with `kit/daylight.py` (`type_card`, `desktop`, `camera`, `cursor`, `status_pill`, `dock`). Put my screen in each desktop shot. Compare each with `reference/frames/` and `examples/keyframes/`: page off-white, type centred and near-black, window square on with a soft shadow, wallpaper soft.
6. **Sheet.** Put the stills on one sheet, numbered, with the voice line, the move and the sound under each. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

7. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and each word lands, and nudge shot starts onto the nearest beat of the music.
8. **Frames.** Write a script that draws every frame at 30 fps from the same functions, animating them over time: type-card words appearing in time with the voice, the cursor path and presses, the screen changing (play my recording, or step between screenshots), camera pushes and whips with `camera()`, pills and dock. Add motion blur on whips and fast pushes (average 3 to 5 sub-frames). Recordings play at their real speed or up to 1.5 times faster, never slowed.
9. **Check frames.** Before the full render, check that text stays still during camera moves (no shimmer or hopping) and that the cursor has a clean rim, then render single frames at the busiest moments and at the deepest push-ins, and check them against "Look" and `reference/frames/`. Fix any blurry screen text (use a bigger source or rebuild that area in code), any type card over eight words, and any screen that sits still.
10. **Sound.** Place the effects from `sounds/` on the typing, press and move times, add the music, and mix. `sounds/README.md` gives the level for each sound.
11. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do alternate type cards and desktop shots, and keep type cards to one plain sentence on an empty off-white page.
- Do show my real light-mode screens square on, on a soft painted wallpaper, and push in until the part that matters fills the frame.
- Do make something happen in every desktop shot, led by the cursor.
- Do keep sounds small and desk-like: typing, clicks, pops.
- Don't tilt screens in 3D, add glows, neon, gradients on type or dark stages; this style is flat and bright.
- Don't put words over the wallpaper or on top of a desktop shot.
- Don't invent a screen for a promo or demo, or show another company's product or logo.
- Don't use more than one accent colour, or colour on type cards.
- Don't hold a still screen with only a slow zoom.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/daylight-desktop/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `reference/frames/` (off-white type cards, light screens on soft wallpaper), without any other company's brand, screens or words.
- Type cards and desktop shots alternate; no type card has more than eight words or any colour.
- Every screen shown is mine (or generic code-built UI in general vibe), sharp and readable at the deepest push-in.
- Every desktop shot has movement inside the screen, and the cursor reacts on the press frame.
- Every on-screen word is spelled right and lands with the voice.
- No text is cut off or too small to read on a phone at the video's size.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
