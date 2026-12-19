---
name: add-a-style
description: Turn an inspiration video into a new style folder for this repo, end to end with no stops. Breaks the video down, works out every video type it suits, picks the tools that give the highest-quality result, finds public-domain sounds, writes the style files, keeps the inspiration video as the style's example, and credits and links its creator.
---

# Add a style from an inspiration video

Use this when someone gives you one or more videos and says "I want a style like this". The result is one new folder in `styles/` per video, usable with the one-line prompt.

**It runs automatically, with no stops.** Pick the name, types, tools, sounds and wording yourself. Don't rebuild the video: the inspiration video is the style's example. No storyboard, no example clip, no image credits. Report once at the end.

## Rules that never change

- **One video, one style.** Several videos dropped together are several styles, never merged. If one video changes look partway, use the part that defines it most clearly and say which part in the report.
- **No crossover between styles.** Each style comes only from its own video: look, motion, wording, reference frames and sounds. Before filing, compare it with every other style in `styles/` and remove anything borrowed. No sound file is shared with another style.
- **No categories from folders.** Where the video came from says nothing about what it is. Work out its video types from the breakdown (stage 2).
- **Copy the feel, not the content.** Describe the look, motion, pacing and sound in your own words. Never reuse the inspiration's logo, brand name, script lines, music or sounds in new videos.
- **Name the style after its look** ("Glass 3D", "Paper cut-out"), never after the creator or brand.
- **Link the original, every time.** Record the link to where the inspiration video was posted (YouTube, Instagram, Dribbble and so on). If it isn't known, find it (file name, watermark, end card) and ask the person who gave you the video. The link goes under the title of `VIDEO.md` as "Original video", in `examples/README.md`, in the README entry and on the site. Just the link: no credit wording and no takedown notice. The breakdown and contact sheet stay private. No client work, ever.
- **Sounds are public domain (CC0) only**, real recordings or packs with a source link. No sounds made in code. No output from ElevenLabs or any generator whose terms forbid sharing the files.
- **The voice for videos made with the style is always the same:** ElevenLabs library voice "Bill - Warm, Trusted, Authoritative", voice ID `qPESHlSSuE2QWQXMt6DT`, newest model, default settings, normal speed. Never a private or cloned voice.
- **You pick the sounds.** You cannot hear audio, so pick by description and how they sit in the mix, and say so in the report.
- **Motion must be real.** A slow zoom on a still does not count as animation.
- **Nothing ever shakes.** Text, screens and the cursor hold still or move smoothly as one piece, in what the style's kit draws (see "Nothing ever shakes" in `playbook.md`, stage 6). Write it into the new style's Checks.

## Stage 1. Break the video down

1. Get the video file, and write down the link to where it was posted ("Link the original, every time" above). If it cannot be downloaded, say so in the report and move on to the next video. Do not work around a block.
2. **Long video (over about 60 seconds): cut a reel first.** Nobody needs to cut anything by hand; do it with ffmpeg:
   - Run scene detection over the whole video and sort the shots into the editing moves they show (title card, presenter with overlay, screen inset, pop-up graphic, list beat, transition, chart, and so on).
   - Make one reel of **30 to 45 seconds**: the **first 20 seconds** (the hook, always the most heavily edited part), then **4 or 5 short moments of 3 to 6 seconds**, one per editing move, each the clearest example of that move. Keep the moments in their original order with hard cuts between them.
   - Write a `reel.md` beside it: each moment's start time in the original, its length, and the move it shows.
   - The reel and `reel.md` are **private**: keep them in Drive next to the source video. They never go in the repo.
   - From here on, work from the reel. Take only the average shot length and words per minute from the full video, so pacing isn't skewed by the cut.
   A video of 60 seconds or less is used whole, with no reel.
3. Pull the evidence with ffmpeg:
   - two frames a second, plus a frame at every cut (scene detection);
   - the audio as a WAV file;
   - a transcript with word timings (Whisper), to measure the speaking pace.
4. Look at every frame. Write the breakdown under the same headings a `VIDEO.md` uses:
   - **Look:** the stage or background, what the subject of a shot is, materials, lighting, colours as hex codes, how many colours.
   - **On-screen words:** fonts (name the closest free font), sizes, where words sit, how many words at once, how they arrive and leave.
   - **Motion and pacing:** average shot length, camera moves, how shots change, words per minute.
   - **Sound:** every sound moment with its time, what happens on screen, and what kind of sound it is (click, whoosh, hit, riser). Find the moments from loudness peaks and check each against the frame. Describe the music: mood, tempo, how loud next to the voice.
   - **How each kind of shot is made:** for every kind of shot, what it is (illustrated 3D, modelled 3D, photo cut-out, flat graphic, kinetic type, UI, real screen, presenter).
5. Save the breakdown and a contact sheet of the frames. Name the style after its look.

## Stage 2. Work out the video types

Go through every type in [`playbook.md`](../../playbook.md#video-types) (promo, product demo, explainer, thought leadership, social short, testimonial) and ask: could this look carry that kind of video well, with the shots it has? Tag the style with **every** type that fits, not only the one the inspiration happens to be. Most looks fit two to four.

For each type, write what the person must send for it (for example, product screenshots for a promo: how many, what size). Promo, product demo and testimonial always need the real assets. Explainer (including tutorials), thought leadership and social short never require product screenshots: if the style shows screens, write the "General vibe" line saying what replaces them (generic, unbranded UI built in code, or the style's own visuals), as [`playbook.md`](../../playbook.md#real-product-or-general-vibe) says. A screen-based style can often take explainer or tutorial videos this way. A type that needs assets the look can't show well (a product demo in a style with no screens) is not a fit.

If the style has a presenter on screen, write its "Presenter" section from the template: the face share choices (about 10%, about 20% recommended at the start, middle and end, about 30%, or all of it; HeyGen Avatar 6 at 1080p is the costliest part), where the face spots go, and, if the inspiration cuts mostly between the face and screens, that it performs best with the person's screen recordings or screenshots.

Then set the **Professional** tag: Yes if the inspiration video was made by or for a well-known company (a launch or promo video from a brand most people in its market know), otherwise No. The company is named only in the credit, never in the style's name or in what the prompt tells the agent to make.

The types go in the style's "Video type and assets" section, the Types column of `styles/index.md`, the style's entry and every matching row of the type table in `README.md`, and the site's filters.

## Stage 3. Pick the tools

Read [`tools.md`](../../tools.md) at the top of the repo. For every kind of shot from stage 1, pick the tool that gives the **highest-quality** result for that look, not the cheapest. For example:

- illustrated, painted or realistic 3D: OpenArt image models (and image-to-video if the picture itself moves);
- model-based 3D (one object that must stay identical, an exact camera path, a product model): Blender;
- every on-screen word, UI, chart and kinetic type: code;
- real products or sites: the person's own screenshots or recordings.

Mark a tool Required only if the style cannot exist without it. Give every other paid tool a free fallback, and say what the video loses with the fallback. If a tool we don't have would clearly do better for this look, note it in the report and in `tools.md` under "Adding a tool".

## Stage 4. Find the sounds

1. From the breakdown, list the sound roles the style needs. Keep it small: three to five effects and one music bed.
2. For each role, find two or three CC0 candidates. Sources that have worked: Kenney's sound packs and CC0 music on opengameart.org; freesound.org filtered to Creative Commons 0 (searching may need a login). Note the file name, pack, page link and licence for each.
3. Pick one per role, by description and by levels against the inspiration's loudness peaks. None may be a file another style already uses.

## Stage 5. Write the style folder

1. Copy `styles/_template/` to `styles/<style-name>/` (lower case, hyphens).
2. Write `VIDEO.md` from the breakdown. Keep every heading from the template and keep "Start here" word for word, so the style runs the same six stages as every other style.
3. Fill in "At a glance" at the top of `VIDEO.md`: good for, not good for, best audience, pros and cons, one or two short sentences each, so a person can tell in seconds whether the style fits. Put the best audience in `styles/index.md` and the good for / not good for line in the style's README entry.
4. Say how the style lays out a shot in each shape (16:9, 9:16, 4:5) and give the still and final sizes for each.
5. Fill in "Recommended tools" from stage 3 and name the Bill voice. Fill in "Video type and assets" from stage 2.
6. Fill in the style's `tools.md` from the template: every tool, why it was picked (pointing to the top-level `tools.md`), free or paid, and the fallback.
7. Put the sounds in `sounds/` as OGG files named by role (`click.ogg`, `hit.ogg`, `music.ogg`), with a `README.md` table: file, what it is for, level in the mix, source and licence.
8. Write the kit code the style needs in `kit/`.
9. Keep this draft outside the repo until stage 7.

## Stage 6. Link the original video

Write the link from stage 1's record: an "Original video" line under the title of `VIDEO.md` (from the template), an "Original video" section at the end of `examples/README.md`, and the same link in the style's README entry. Don't make an example clip: the original is the example.

## Stage 7. File it

1. `examples/`: the inspiration video as `preview.mp4` (the reel for a long video), a 3 second `preview.gif` (480 px wide, under 2 MB), `preview.jpg`, and one key frame per scene in `examples/keyframes/`, with a `README.md` ending in its "Credit" section. `reference/`: frames that show the look, with a `README.md`. `kit/`: the style's code.
2. Add the style to `styles/index.md` (with all its types and the Professional tag) and to `README.md` (its entry under "All styles", and its name in every matching row of the type table), with its one-line prompt: `Make a <Style name> video with https://github.com/VideoAEO/awesome-videos-md`. In the Status column: "Ready. Example is the credited inspiration video".
3. Check the original video link is in all three places and works. Check `VIDEO.md` tells the agent to copy the look, never the original's logo, brand, script or music. Run the crossover check, then send it as `CONTRIBUTING.md` says.
4. Report: style name, link, types, Professional yes or no, the tools picked and why, any better tool we lack, the sounds picked (say you couldn't hear them), and the original video link, saying plainly if it is still missing.

## Stage 8. Find the key moments (for the style page)

The style's analysis page shows 4 to 6 key moments, rebuilt from scratch in code. Nothing from the original goes on it: no clips, frames or stills, only the "Original video" link. Find the moments like this:

1. **Flag every move over the whole video.** Run ffmpeg scene detection (`select='gt(scene,0.12)'`) for the cuts, and score motion on every frame at full frame rate (mean pixel change between frames on a small greyscale copy). Peaks without a cut are pushes, flares and fly-pasts. Note the stage or background colour per frame too, so you can see when the look swaps.
2. **Skim at 2 to 4 frames a second** as contact sheets with timestamps, to name each layout and shot type.
3. **Go to full frame rate only around the flagged moves** (a sheet of 20 to 26 frames over each move) to read its timing and easing: how long it takes, where it is fastest, what it overshoots, how it enters and exits. Read counters and typing speed off the frames.
4. **Pick 4 to 6 moments** that repeat or are the most distinctive, and check each against `VIDEO.md`. Where the frames disagree with `VIDEO.md`, fix `VIDEO.md`.
5. **Rebuild each moment as a 2 to 4 second silent loop** in the style's kit code, at the measured timing, with our own words and a made-up product. Don't mirror the original's sentences: change the words and the sentence shape.
6. Write the timings into the page's style values and the move notes.
