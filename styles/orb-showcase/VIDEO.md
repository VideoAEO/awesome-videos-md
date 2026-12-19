# Orb Showcase video style

A software promo on a deep stage tinted with one brand colour, built around a giant glowing orb: it holds a cluster of app-icon bubbles beside a list of jobs, then becomes a dome of light over the product, and bright light-mode screens tilt and fly past in 3D before big closing words and a web address typing into a pill. Made for promos of software that replaces a pile of tools, in 16:9 first. Everything is drawn in code from the person's screenshots, so no image tool is needed.

> **Credit.** This style is inspired by a promo for Taskip by [Taskip](https://taskip.net). All credit for the original video goes to them. This file describes the editing style in our own words. It is not a 1:1 copy of that video, and videos made with it won't be either.



## At a glance

| | |
|---|---|
| **Good for** | Promos for software that replaces a pile of tools ("one place for X, Y and Z"), product overviews, and tutorials in the general vibe. |
| **Not good for** | Thought leadership, social shorts and testimonials. Single-feature products with few screens. Videos under about 45 seconds. |
| **Best audience** | Small-business and SaaS buyers comparing tools: owners, operations and marketing teams. Product launch and homepage hero audiences. |
| **Pros** | Feels like a big-brand launch video. Shows many screens and features in one minute. No image tool: drawn in code. |
| **Cons** | Needs 5 to 10 good screenshots and a clear list of jobs for a promo. Busy and fast, so a viewer can miss details. Longer than most social formats. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/orb-showcase
```

Then open and look at every image in `styles/orb-showcase/reference/` and pull a few frames from `styles/orb-showcase/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Images | None needed. The stage, orb, dome, icon bubbles, frames and words are drawn in code (`kit/orb.py`); the pictures are my own screenshots | Not needed |
| Moving clips | Not needed. Every move is done in code. A short stock clip of a person is optional (see "Look") | Not needed |
| Sound effects | The set in `sounds/`: pop, tick, whoosh, hit. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with Pillow and NumPy, the Inter font | Free |

Only Claude and the free tools are required. ElevenLabs makes it sound better; a missing paid tool is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product screenshots: one per shot that shows the product, five to ten in all (this style shows many screens), PNG or JPG, at least 1600 px wide. One of them a main dashboard or overview for the dome reveal. A logo (SVG, or PNG with a transparent background). The list of four to eight jobs the product handles (for example "Leads and sales pipelines", "Quotes and invoices") | The brand accent colour (otherwise taken from the site); the web address or offer page for the end; a short stock clip of a person at a desk looking stressed, which you have the rights to use |
| Product demo | A screenshot of every step shown, in order, same size as above, and a logo | Same as promo |
| Explainer (including tutorials) | None in general vibe: the list of four to eight jobs or steps the video covers. To show my own product: a screenshot of every step, same size as above | Logo; the accent colour |

**General vibe (no screenshots):** an explainer (including a tutorial) can run with no screenshots. The orb's bubbles hold generic icons, and the dome and tilting screens show generic, unbranded light-mode interfaces built in code with plain labels. They must not copy any real product. A promo or product demo always needs my real screenshots, logo and list of jobs.

**Does not make:** thought leadership, social short or testimonial. The style needs several screens and a list of jobs or steps, and runs 45 to 70 seconds. Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from one inspiration video (66 s, green). It is kept here so you can see the look, motion and pace for yourself.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video (66 s, 16:9) | Watch it first. Pull a frame every fifth of a second around each move: the words building, the orbit of tools around a person icon, the tools pulled into a small orb, the orb growing to fill the left of the frame, the list of jobs, the dome reveal, the floating keywords, the screens tilting past, the closing words, the URL pill |
| `examples/keyframes/` | Six frames from the video, one per scene | Check every still and shot against them |
| `reference/inspiration/` | Fourteen frames from the video, named by time | The target for colour, glow, type and layout |
| `kit/inspiration.mp4` | The same video, beside the code | Compare your frames with it side by side |

The video in `examples/preview.mp4` is the source of truth. The key frames in `examples/keyframes/` are supporting context: look at them whenever you make or judge a still or a shot, so the result matches the video's look as closely as possible. Where a key frame and the video differ, go by the video.

There is no sample storyboard for this style yet; the first real video made with this prompt adds one.

Copy the look, not the content. The inspiration video belongs to another creator and shows another company's product: never use its brand name, logo, screens, words, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. The style is made for 16:9, 1920x1080. For 9:16 (1080x1920), put the orb at the bottom of the frame (its top third showing) with the icon bubbles in it and the job list above it, centred; screens fill about 90 percent of the width and tilt less (about half); the dome rises from the bottom. For 4:5 (1080x1350), keep the 16:9 layouts but move words above the orb and screens. Type sizes below are for 1920x1080; scale them with the short side.
- **Stage.** Never pure black. A deep version of the accent colour: near-black at the edges (the accent mixed about 93 percent toward black; `#011811` in the inspiration), rising to a lit centre (about 60 percent toward black; `#065F41`). Big, soft, slow-moving bands and shafts of lighter accent light sweep across the background, like light through water. Faint grain and a vignette.
- **One colour of light.** The accent glows; everything bright is the accent, a pale tint of it, or white. The default accent is mint `#13F9AF` (pale tint `#B9FCDF`). If I said yes to a site's brand, its main colour replaces it everywhere, and the stage is tinted with it. Real colour appears only inside screenshots and app icons.
- **The orb.** The heart of the style: a giant sphere of light, its rim bright and thin, its inside a smooth gradient that is brighter toward the rim, with a wide glow outside. It is usually cut by the frame: centred off the left edge, filling the left third, or rising from the bottom as a dome. It moves through the video:
  - *Small orb:* a ball of light in the centre with small icons inside and tiny glowing dots orbiting it.
  - *Side orb:* grown huge, cut by the left edge, holding a cluster of round app-icon bubbles in its lower half, with the job list to its right.
  - *Logo bubble:* a clear glass bubble with my logo inside, which then grows into...
  - *Dome:* a half-sphere rising from the bottom of the frame with my main dashboard screen inside it, as if under glass.
- **App-icon bubbles.** Round discs, white or in a tool's own colour, each with one tool's icon, packed together and overlapping slightly, 120 to 170 px. Use simple generic icons (a chat bubble, a calendar, a mail envelope, a chart) drawn in code, never real companies' logos unless they are tools I named and allowed.
- **The orbit.** Early on: a small round person icon in the centre, with a thin ring around it and 10 to 14 small tool icons spaced around the ring, turning slowly; a short label under the icon.
- **Screens.** My screenshots, light-mode if I have them, each in a thick glowing frame of the accent colour (rim about 6 px with a wide soft halo), tilted 10 to 20 percent in 3D (one side nearer), often several stacked or sliding past each other. In close-ups a screen is cropped big so its edges run off the frame. Screens are never shown flat and full frame.
- **Stock clip (optional).** If I sent one: a short clip of a person at a desk, first in a small rounded card with the glowing frame, then full frame for a second. Never use a recognisable person I have not cleared.
- **End.** Big closing words one after another, then the web address typing into a long glowing pill.
- **Screens are mine.** Only use the screenshots I sent. Never invent a screen, use a stock interface, or show another company's product.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts), Medium for words, SemiBold for headings, Bold for the closing words. If I said yes to a site's brand and its headline font is free, it replaces Inter.
- **Case:** sentence case or title case for job names ("Projects and Tasks").
- **One accent word.** In each line one word is in the accent colour, usually the first noun ("**Leads** and Sales Pipelines") or the key word ("Keep **clients** happy"); the rest white `#F5F7FA`. Big single words may be fully accent.
- **Sizes:** the opening line about 44 px (small, centred high); job names 72 to 84 px, right of the orb, with a small round icon bubble to their left; floating keywords 30 to 44 px; the heading among them about 56 px in accent; closing words 110 to 200 px; the URL 56 px.
- **Floating keywords:** at one point, six to eight short labels ("documents", "client portals", "invoices and quotes") drift around a centred heading at different sizes and depths, some blurred, before the camera flies through them.
- **Few words at once.** One job name, one heading, or one closing phrase. Never a sentence across the frame.

## Motion and pacing

- **Busy and flowing.** A new idea about every 2 to 3 seconds, something moving every half second. Most changes are moves (the orb grows, the dome rises, screens fly through), with hard cuts only into and out of the stock clip and between screen groups: about eight in 66 seconds.
- **How the inspiration is timed** (66 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2.5 s | The opening line builds word by word, small, high in the frame |
  | 2.5 to 7 s | The orbit: person icon, ring of tools turning, label "too many tools" |
  | 7 to 8.5 s | The tools are pulled into a small orb |
  | 8.5 to 23 s | The orb grows huge on the left, icon bubbles inside; job names change on the right about every 1.7 seconds, each with its small icon bubble popping in |
  | 23 to 28 s | Stock clip in a glowing card, then full frame |
  | 28 to 30 s | "The better way" builds with a small sparkle |
  | 30 to 35 s | Logo bubble, which grows into the dome over the main dashboard; the camera pushes in |
  | 35 to 41 s | Floating keywords around a heading; the camera flies through them to a big tilted screen and a caption beside it |
  | 41 to 56 s | Screens: tilted, stacked, sliding and swinging past, each with a one-to-three word label |
  | 56 to 61 s | Closing words: "All", "In one place", then three short promises |
  | 61 to 66 s | The URL types into the pill and holds |

- **Words:** each word slides up a little out of a blur (about 12 px to 0) as it lands, about 0.2 seconds apart, in time with the voice. Big closing words arrive with a fast horizontal motion blur, as if thrown in.
- **The orb:** grows smoothly (ease in-out, about 1 second) from small to huge; its glow breathes slightly. Icon bubbles inside drift gently and rotate a few degrees.
- **Screens:** fly in from deep (scale 70 to 100 percent) while turning from about 35 to 15 percent tilt, keep drifting, and swing out sideways for the next one. Stacked screens slide apart like cards.
- **Camera:** always moving. A slow push or drift in every shot; fast flies through keywords and between screens with motion blur (average 3 to 5 sub-frames).
- **Pops:** icon bubbles and small icons scale in from 0 to 110 to 100 percent in about 0.25 seconds.
- **Close:** the URL types in at about 12 letters a second with a blinking caret, then holds about 2 seconds.

## Sound

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear, friendly, upbeat library voice and tell me which. Direct it as someone who gets the viewer's frustration and has the fix. Get word-level timings with it.
- **Music:** one bright, bouncy electronic bed with a clear beat, about 90 to 100 beats a minute, no vocals. Use `sounds/music.ogg` unless I ask for a new one. Keep it about 14 LU under the voice, ducked a little while the voice speaks, and change job names and screens on its beat.
- **Sound effects:** use the set in `sounds/` (`pop.ogg`, `tick.ogg`, `whoosh.ogg`, `hit.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Pop | An icon bubble popping in next to each job name, tools landing in the orb | "A soft round bubble pop, short, bright, friendly" |
  | Tick | Words landing on the beat, letters typing into the URL pill (every second or third letter) | "A tiny soft digital tick, very short, quiet" |
  | Whoosh | The orb growing, a fly through keywords, each new screen group | "An airy whoosh, smooth, about one second" |
  | Hit | The dome reveal and the first closing word | "A short, deep, muffled impact, punchy, no ring" |

  Put each effect's loudest point exactly on the frame where the word, pop or move lands. This style is busier than most: about one sound moment a second is right, at least 0.4 seconds apart; drop a pop or tick when the voice is dense.
- **Mix:** voice normalised to about -16 LUFS. Pop about 20 dB under the voice, tick about 24 dB under, whoosh about 18 dB under, hit about 12 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script for the target length (45 to 70 seconds) at about 150 words a minute, in this order: the daily pain in one line; the pile of separate tools; the list of jobs, a few words each; a moment of frustration; "the better way" and the product's name; what the product does, one line per screen; three short promises; the web address or offer. Every claim comes from my site or what I sent. Mark the accent word of each line in bold. Show me the script as plain text and wait for my yes before step 2.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots following the inspiration's order (opening line, orbit, small orb, side orb with job names, optional stock clip, "the better way", logo bubble into dome, floating keywords, screens, closing words, URL). For each shot write: the voice line, which of my screenshots it uses, the on-screen words, the move, and which sound lands where. Check every screen shot has a screenshot. Save it as `storyboard.md`.
3. **Cost check.** Everything is drawn in code, so the only paid step is the ElevenLabs voice. Tell me the cost, or that it is free if I am recording the voice.
4. **Stills.** Draw one frame per shot in code at the video's size with `kit/orb.py` (`stage`, `orb`, `icon_bubble`, `screen_frame`, `perspective`, `place`, `url_pill`, `words`, `vignette`). Put my screenshot inside each frame. Compare each frame with `reference/inspiration/` and `examples/keyframes/`: the stage must be tinted (never pure black), the orb rim bright and thin, the screens tilted in glowing frames, and only one colour of light.
5. **Sheet.** Put the stills on one sheet, numbered, with the voice line, the move and the sound under each, and three or four frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and each word lands, and nudge shot starts onto the nearest beat of the music.
7. **Frames.** Write a script that draws every frame at 30 fps from the same functions, animating over time: words revealed in time with the voice, the orbit turning, the orb's centre and radius, bubble pops, the dome rising, screen scale, tilt and position, the background light bands drifting, the URL typing. Add motion blur on the fast moves. Grain changes every frame.
8. **Check frames.** Before the full render, render single frames at the busiest moments and check them against "On-screen type" and `reference/inspiration/`. Fix any text that is cut off, covered by the orb or a screen, or too small to read on a phone.
9. **Sound.** Place the effects from `sounds/` on the pop, word and move times, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do tint the whole stage with the accent colour, never pure black, and keep soft light bands moving behind everything.
- Do build the video around the orb: small, then huge on the side, then the dome over the product.
- Do show my real screens, light-mode, tilted in 3D inside thick glowing frames, moving past one another.
- Do keep something moving every half second.
- Don't copy the inspiration content. Copy the look.
- Don't invent a screen, use a stock interface, or show another company's product or logo.
- Don't show a screen flat and full frame.
- Don't use more than one accent colour outside the screenshots and app icons.
- Don't put a long sentence on screen.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video look like the same series as `reference/inspiration/` (tinted stage, the orb, glowing tilted screens), without any of its brand, screens or words.
- Every screen shown is one of my screenshots, readable, in a glowing tilted frame.
- Every on-screen word is spelled right and lands on the same frame as the voice says it.
- No shot holds a still frame; something moves in every shot.
- No text is cut off, covered by the orb or a screen, or too small to read on a phone at the video's size.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
