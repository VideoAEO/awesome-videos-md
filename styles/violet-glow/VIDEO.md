# Violet Glow video style

A fast, vertical short in the dark. Bold white words glow on a near-black violet stage, one key word at a time, with a violet highlight bar swiped across it as if selected with a mouse. Dark chrome icon badges (a speech bubble, a play button, a scroll-down arrow, a magnifier) float beside the words or drift past out of focus. The signature move: the whole frame flashes, shrinks into a post card on a light grey social feed, tilts and drifts while the likes count up and the caption types in, then cuts hard back to the dark. It suits one sharp idea told in under 30 seconds: a quote, a turn of thought, a launch teaser, a "stop waiting" push for Shorts, Reels and TikTok.

## At a glance

| | |
|---|---|
| **Good for** | Very short, punchy vertical videos (under about 30 seconds): one idea, a hook, a quick teaser. |
| **Not good for** | Product demos, longer explainers, testimonials, and anything that needs app or website screens: interface screens look off-style here. |
| **Best audience** | Social viewers on Shorts, Reels and TikTok: productivity, creator, tech and self-improvement content. Younger, mobile-first audiences. |
| **Pros** | Bold and glowing: stands out in a dark feed. The words and motion are drawn in code; only the chrome badges need an image tool. Works with no assets at all. |
| **Cons** | Only for short videos. Needs an image tool for the chrome badges to look right. Can't show your product's interface. The dark violet look is strong and may not fit every brand. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/violet-glow
```

Then open and look at every image in `styles/violet-glow/reference/` and pull a few frames from `styles/violet-glow/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/violet-glow/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Images | **OpenArt** (or a similar image generator), for the three to four chrome icon badges (see "Chrome badges"). Use it for the storyboard too, so the storyboard shows the real look | Claude draws simple glowing shapes in code instead: soft violet orbs, a ring. The video still works, but it loses most of the style's polish |
| Moving clips | Not needed. Every move is done in code | Not needed |
| Sound effects | The set in `sounds/`: click, pop, glitch, whoosh, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings. A short teaser can skip the voice and let the words, music and sounds carry it, as the example does | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Inter Tight and Inter fonts | Free |

Only Claude and the free tools are required. The paid tools make it look and sound better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** social short, thought leadership, promo (teaser only).

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | None. Every word and glow is made in code, the badges with the image tool | Logo for the end card (SVG or PNG, transparent background); my social handle for the post card |
| Thought leadership | None | Logo; the link to the post the video is drawn from |
| Promo (teaser) | None. The product is named in words and shown as one chrome badge made from its idea (for example a chrome envelope for an email tool), never as a screenshot | Logo; one product photo (not a screenshot) to sit inside the post card; one brand accent colour to replace the violet |

**General vibe (no screenshots):** this style never shows app or website screens. The only "screen" is the post card in the zoom out, and it holds the video's own previous frame.

**Does not make:** product demo, explainer or testimonial, or a promo that has to show the product's interface. This style is one fast idea in under about 30 seconds and has no room for steps, screens or a customer's story. Suggest a style from `styles/index.md` that does.

## Reference images

This style's example was made with this prompt. Nothing from the video that first inspired the style is kept here.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The example video (11.5 seconds, 9:16, no voice: words, sound effects and music) | Watch it first. It is the source of truth for look, pace and the zoom out to the post card |
| `examples/keyframes/` and `reference/frames/` | One frame per scene of the example | The target for type, glow, colour and layout |
| `reference/stills/` | The four chrome badges used in the example (cut out, transparent) | Give two of them to the image tool as a style reference for new badges, and compare each new badge with them |
| `reference/avoid/` | Off-style results from making the example: interface screens on the stage (a blog page, an AI answer) and a realistic device (a chrome computer mouse) | Never make anything that looks like these |
| `examples/storyboard.jpg` | The storyboard sheet the example was built from | The target for what a storyboard sheet looks like |
| `kit/` | The code that drew and rendered the example | Start from it rather than writing the renderer from scratch |

Look at the frames and stills whenever you make or judge a badge, a frame or a shot. Where an image and the video differ, go by the video.

## Look

- **Frame.** The size I chose in stage 1. The style is made for vertical 9:16, 1080x1920, with everything important in the middle 60 percent of the height. For 16:9 (1920x1080), keep the lockups centred and a little smaller (the big word about 120 px), put the badge to the left of the words instead of above, and keep the post card in the centre at about 60 percent of the height. For 4:5 (1080x1350), keep the 9:16 layout and move the lockup up to about 40 percent down. Type sizes below are for a short side of 1080 px.
- **Stage.** Near-black with a violet cast: `#05000B` at the edges rising to `#190036` in a soft radial glow behind the words. Strong vignette. Very faint film grain that changes every frame. In most scenes one huge, dark violet sphere (`#2A0A55` to `#3B1470`, lit from the top left, with a darker shadow rim on its far edge) fills a lower corner like the edge of a planet, cut by the frame. It drifts slowly, so the stage never sits still.
- **Glow on everything bright.** White words and bright edges bloom: a wide soft halo in violet-magenta (`#DC43F1` at 25 to 40 percent) around the type, plus a slight red and cyan colour fringe (chromatic aberration, 2 to 3 px) at the edges of white shapes. This fringe and glow are what make it this style.
- **Colours.** White text `#F5F0FA`. Violet accent `#9E05DD` (the selection bar, italic verbs). Magenta `#DC43F1` (glow, the lockup bar `#C828E6`). The final big word in deep violet `#5B1E86` to `#9E05DD`. If I said yes to a site's brand, its main colour replaces the violet accent and tints the glow.
- **Chrome badges.** Three to four per video, never more than two sharp on screen. Each is a simple, thick icon (a speech bubble, a play button on a disc, a chevron arrow on a disc, a magnifier) in dark brushed metal with polished chrome bevelled edges, lit from above with a violet and magenta rim light, as in `reference/stills/`. Keep them one family: same metal, same light, same thickness. Pick icons that stand for the words of the scene. Never realistic devices or gadgets (no computer mouse, phone or laptop), never a real brand's logo. They either sit sharp beside a lockup as its picture or drift past the frame edges heavily out of focus.
- **No interface screens.** No app windows, web pages, dashboards, chat screens or calendars on the stage: they look flat and break the style. Show an idea with a word and a badge instead.
- **The post card (the one screen).** Once per video: the previous dark frame becomes a square card with rounded corners (about 34 px) on a light grey feed (`#E6E6E6` in the middle to `#BDBBBD` at the corners). Above it a small round avatar and the handle (mine, never a real person's) with a three-dot menu; under it a heart, comment and share row with small counts, and a one-line caption that types in word by word and wraps. The whole scene has faint horizontal scan lines and a slight colour fringe, as if a phone were filmed up close. A promo may put one product photo in the card instead.
- **End card (optional).** Near-black stage, wordmark or logo centred in white with the glow, one short line under it.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter Tight (free, Google Fonts). Inter for the words on the post card.
- **Case:** all lowercase in the lockups, sentence case on the post card.
- **The key word:** Inter Tight ExtraBold, about 150 to 260 px, tracking -4 percent. The verb or the turn word may be ExtraBold Italic in magenta-violet (`#BE3CF5`) with a strong magenta halo.
- **The selection.** Once per video, the key word gets a solid violet bar (`#9E05DD`) that covers the top two thirds of the lowercase letters, so the bottoms of the letters show white below it, the way a text selection sits a little high. A small white mouse pointer drags it from left to right. A small line in Inter Tight Medium Italic, about 46 px, arrives under it one word at a time.
- **Lockups.** Short phrases stacked into a tight block of mixed sizes, lines overlapping slightly: two small lines (Inter Tight Bold, about 56 px) above one big word (ExtraBold, about 170 px, on a magenta bar) and one small word under it, right-aligned to the big word. A chrome badge sits to the left of the block, about twice as tall as the big word.
- **Hero badge.** A badge large and sharp in the upper half, a small line (about 54 px) under it and one big glowing word (about 200 px) under that.
- **Final stack.** Three short words stacked and centred, overlapping a little, each one bigger than the last: the first about 110 px, the second about 175 px, both white with a strong colour fringe; the third about 260 px in deep violet, out of focus as if it is still arriving.
- **Few words at once.** One key word, or one lockup of up to seven words. Never a sentence in the middle of the frame.
- **Position:** centred horizontally, the middle of the type at about 38 to 50 percent down the frame.
- **Brand:** if I said yes to a site's brand and its headline font is free, it replaces Inter Tight for the big words only.

## Motion and pacing

- **Fast, but scenes run longer than the words.** A new scene every 1.5 to 2.5 seconds; inside a scene a new word or word group lands every 0.15 to 0.4 seconds. Background, badges and camera keep moving through word changes, so a word change is never a cut.
- **How the example is timed** (11.5 seconds, no voice; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0.0 to 2.0 s | "your best" builds, "ideas" builds letter by letter out of order, the pointer drags the violet bar across it, "are stuck in a blog" arrives under it word by word |
  | 1.95 to 2.45 s | Light-bar wipe to the next scene |
  | 2.0 to 3.9 s | The scroll-down badge slides in from the left and sharpens; "buyers", "don't" build; "scroll" arrives grey, its magenta bar grows and it snaps white; "anymore" lands |
  | 3.9 to 5.4 s | Hard cut. "they", then "ask" builds letter by letter in glowing italic; the speech bubble and magnifier drift past, racking in and out of focus |
  | 5.4 to 7.2 s | Hard cut. The play badge rises into focus and grows; "pulled from a" builds word by word, then "video" glows in |
  | 7.2 to 9.6 s | Zoom out to the post card: flash, shrink into the card on the grey feed in about 0.3 s, then the handle, likes counting up and the caption typing in while the card tilts and drifts up |
  | 9.6 to 11.5 s | Hard cut. Final stack "make", "it", "move" builds; fade to black over the last 0.2 s |

- **Word builds:** each word arrives out of a short blur (about 12 px to 0), dim grey first and full white about 0.1 seconds later. Key words may build letter by letter, out of order, over about 0.3 seconds. Words leave with the scene, never by fading slowly.
- **The selection:** the pointer appears a beat before the bar, then moves across the word in about 0.4 seconds while the violet bar grows behind it.
- **Camera always moving.** A slow push of 5 to 6 percent across every shot, a gentle drift of the stage and badges, and rack focus: badges blur in and out as they pass the camera.
- **The light-bar wipe:** once per video. A vertical bar of violet light (about one eighth of the frame wide, with a bright thin core and a soft violet haze) sweeps across the frame from left to right in about 0.5 seconds. Left of the bar is the new scene, right of it the old one.
- **Zoom out to the post:** the frame flashes a little brighter for two or three frames, then shrinks into a rounded square card as the grey feed appears around it, in about 0.3 seconds. The card then tilts a few degrees in 3D (one side nearer) and drifts up slowly while the handle, counts and caption arrive. About 2.4 seconds in all. This is the style's signature: every video in this style has it.
- **Hard cuts:** into and out of the post card scene and between dark scenes, on the beat, with a two-frame brightness flash.
- **Close:** the last word holds about a second, then a short fade to black or the end card.

## Sound

- **Voice (optional):** for a longer piece or anything that needs explaining, one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed. Tell me which voice you are using when you show the script, and use a different one if I name it. Direct it as a calm, certain coach speaking to one person, with short pauses before the key words. A short teaser can have no voice at all; then the words are timed to the music's beat.
- **Music:** one dark, steady electronic bed with a clear pulse and no vocals, about 95 to 100 beats a minute. Use `sounds/music.ogg` unless I ask for a new one. With a voice, keep it about 13 LU under the voice and ducked a little when the voice speaks. Without a voice it carries the video. Cut scenes on its beat.
- **Sound effects: subtle, few, on the big moments only.** Use the set in `sounds/`. One effect per scene change, not one per word or per badge; about one effect a second at most:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Click | The pointer selecting the key word, and the lockup's big word snapping white | "A tiny crisp computer mouse click, very short, dry" |
  | Pop | The hero word ("video" in the example) | "A soft round digital pop, short, like a notification bubble" |
  | Glitch | The light-bar wipe, as the bar enters | "A very short digital glitch crackle, bright, a tenth of a second" |
  | Whoosh | The light-bar wipe, the hero badge rising, the zoom out to the post card | "A fast airy swish, very short, smooth" |
  | Hit | Each main scene change on the beat and the last word of the final stack | "A deep electronic sub hit, short and tight, no crackle" |

  Put each effect's loudest point exactly on the frame where the word or cut lands. The example uses 13 effects in 11.5 seconds.
- **Mix:** effects sit well back: click about 30 dB under the voice (or under the music's peaks when there is no voice), pop about 30 dB under, glitch about 27 dB under, whoosh about 25 dB under, hit about 18 dB under. They should be felt more than heard. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken (or on-screen) script for the target length, at about 140 words a minute, in very short lines of 2 to 7 words, built as a turn: a common belief, the flip, the push to act now. Keep every fact in the source. Mark the one key word of each line in bold: that word becomes the big word on screen. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into scenes of 1.5 to 2.5 seconds. Use these scene kinds, and every video has the post card zoom out once: the selected word, the lockup beside a badge, the glowing verb with drifting badges, the hero badge with its word, the post card zoom out, the final stack. No kind more than twice in 30 seconds. No interface screens. For each scene write: the line, the words on screen and how they build, the badge, the camera move, and which sound lands where. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Each badge needs one image, three to four for the whole video; everything else is code. Look up the current credit cost, tell me the total, and offer the free route if it is high.
4. **Badges.** Generate each badge with the image tool now, before the storyboard sheet, so the sheet shows the real look. Make each a square image on pure black, giving two images from `reference/stills/` as the style reference. Use this prompt, changing only the icon:

   > Studio product photo of a single thick 3D icon: [ICON, e.g. a speech bubble with a small tail / a raised play triangle on a round disc / a downward chevron arrow on a round disc], made of dark brushed metal with polished chrome bevelled edges, like a luxury watch case, lit from above with a violet and magenta rim light, floating centred on a pure black background, whole object in frame with empty black space around it, shallow depth of field, high contrast, moody, square. No text, no letters, no logos, no hands.

   Regenerate any that has text, a coloured background, a cartoon or plastic look, or looks like a real device or a real app's icon. Cut each one off its black background (keep the alpha channel); `kit/cutout.py` does it.
5. **Sheet.** Build one frame per scene in code at the video's size (badges, glow and words placed as in "Look"), put them on one sheet, numbered, with the line and the move under each. `kit/storyboard.py` is the example's sheet. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If the video has a voice, generate it in one take with word timings (or get them with Whisper from my recording), work out when each scene starts and each word lands, and nudge scene starts onto the nearest beat of the music. Without a voice, time the words to the beat.
7. **Frames.** Write a script that builds every frame at 30 fps: the violet stage, vignette, grain, the planet sphere, the badges with depth blur and drift, the letter builds and the selection bar, the bloom and colour fringe over the whole frame last, the light-bar wipe, the post card zoom out, and the close. Bloom: blur a copy of the bright parts by about 30 px (and a wider copy by about 90 px), tint it toward `#DC43F1`, add it back at about 45 percent. Fringe: shift the red channel 3 px left and the blue 3 px right. `kit/vg.py` and `kit/render.py` do all of this; start from them.
8. **Check frames.** Before the full render, render single frames at the busiest moments and check them against "Look", `reference/frames/` and `reference/avoid/`. Fix any text that is cut off, too thin to read on a phone, or a different size, weight or position from what this file says, and any badge that overlaps a word.
9. **Sound.** Place the effects from `sounds/` on the cut and key-word times, add the music, and mix as "Sound" says. Fewer is better.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1080x1920, 1920x1080 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the stage near-black and violet, with glow and colour fringe on every bright edge.
- Do keep one key word or one lockup on screen at a time, and build words letter by letter or word by word.
- Do keep the camera moving in every shot, and cut on the beat.
- Do include the zoom out to the post card once in every video.
- Do make the chrome badges with the image tool, as one matching family, and set every word in code.
- Don't put interface screens (apps, web pages, chats, dashboards, calendars) on the stage.
- Don't use realistic devices (mouse, phone, laptop) or real app icons as badges.
- Don't put a sound effect on every word. Keep them few and quiet.
- Don't use bright backgrounds outside the post card scene, or more than two sharp badges at once.
- Don't hold a scene longer than about 3 seconds, and don't let anything sit frozen.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/violet-glow/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and "On-screen type" and look like the same series as `reference/frames/`, with nothing like `reference/avoid/`.
- Every on-screen word is spelled right and, with a voice, lands on the same frame as the voice says it.
- Every bright edge has the glow and the slight colour fringe.
- The post card zoom out is in the video, once.
- No shot holds a still frame; something moves in every shot.
- No text is cut off at the video's size, and all of it reads on a phone.
- The sound effects sit under the music (and voice) and never feel busy.
- No real app interface, logo, handle or clear face appears.
- The final file plays from start to end with sound.
