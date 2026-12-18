---
name: add-a-style
description: Turn an inspiration video into a new style folder for this repo, end to end with no stops. Breaks the video down, works out every video type it suits, picks the tools that give the highest-quality result, finds public-domain sounds, writes the style files, makes a 15 second example clip with them, and files it with no trace of the inspiration.
---

# Add a style from an inspiration video

Use this when someone gives you one or more videos and says "I want a style like this". The result is one new folder in `styles/` per video, usable with the one-line prompt.

**It runs automatically, start to finish.** Don't stop for a yes at any stage: pick the name, types, tools, sounds and wording yourself. Before anything goes in the repo, make a 15 second example clip with the new style (stage 6): a storyboard first, then the clip. That clip is the only preview the style ever has. Say what the clip will cost in credits in the report. Report once at the end.

## Rules that never change

- **One video, one style.** Several videos dropped together are several styles, never merged. If one video changes look partway, use the part that defines it most clearly and say which part in the report.
- **No crossover between styles.** Each style comes only from its own video: look, motion, wording, reference frames and sounds. Before filing, compare it with every other style in `styles/` and remove anything borrowed. No sound file is shared with another style.
- **No categories from folders.** Where the video came from says nothing about what it is. Work out its video types from the breakdown (stage 2).
- **Copy the feel, not the content.** Describe the look, motion, pacing and sound in your own words. Never reuse the inspiration's logo, brand name, script lines, music or sounds in new videos.
- **Name the style after its look** ("Glass 3D", "Paper cut-out"), never after the creator or brand.
- **No trace of the inspiration in the repo or on the site.** Not the video, not frames, not stills, not a reel, not a mention of where the style came from. The breakdown, frames, contact sheet and any reel stay private (in a working folder outside the repo). Everything in `examples/` and `reference/` is made by us with the style's own `VIDEO.md`. No client work, ever.
- **Sounds are public domain (CC0) only**, real recordings or packs with a source link. No sounds made in code. No output from ElevenLabs or any generator whose terms forbid sharing the files.
- **The voice is always the same:** ElevenLabs library voice "Bill - Warm, Trusted, Authoritative", voice ID `qPESHlSSuE2QWQXMt6DT`, newest model, default settings, normal speed. Never a private or cloned voice.
- **You pick the sounds.** You cannot hear audio, so pick by description and how they sit in the mix, and say so in the report.
- **Motion must be real.** A slow zoom on a still does not count as animation.

## Stage 1. Break the video down

1. Get the video file. If it cannot be downloaded, say so in the report and move on to the next video. Do not work around a block.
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

Then set the **Professional** tag: Yes if the inspiration video was made by or for a well-known company (a launch or promo video from a brand most people in its market know), otherwise No. Never write the company's name in the repo; the tag is enough.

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

## Stage 6. Make the 15 second example clip

Test the style the way a user would, and make the preview. Work only from the new `VIDEO.md`, its kit and its sounds, not from the inspiration. If you find yourself using something that is not written in `VIDEO.md`, add it to the file first.

1. **Script:** about 35 to 40 words (15 seconds) on a neutral subject that suits the style's main type, in your own words. Nothing from the inspiration's script or brand. Use a made-up brand, never a real company (ours included).
2. **Storyboard:** split it into 4 to 6 shots (voice line, what is on screen, on-screen words, motion, sound). Make one still per shot as the style's "Build steps" say, with the tools from stage 3. Put them on one sheet with the words and voice line under each. Check every still against "Look" in `VIDEO.md`; regenerate any that drift and keep the off-style ones for `reference/avoid/`.
3. **Clip:** voice it with the Bill voice and get word timings. Build the shots, words and motion as `VIDEO.md` says, add the style's sounds at the planned moments and mix (voice about -16 LUFS, music about 25 LU under the voice, effects 16 to 24 dB down). Check the frames yourself against "Look", "Motion and pacing" and "Checks". If it misses the style, fix `VIDEO.md` first, then rebuild from it.

## Stage 7. File it

1. `examples/`: the clip as `preview.mp4`, a 3 second `preview.gif` (480 px wide, under 2 MB), `preview.jpg`, the sheet as `storyboard.jpg`, and one key frame per shot in `examples/keyframes/`, with a `README.md`.
2. `reference/`: the clip's raw stills in `reference/stills/`, four or five finished frames in `reference/frames/`, off-style stills in `reference/avoid/`, with a `README.md`. All made by us.
3. `kit/`: the code that built the clip, with a short README.
4. Add the style to `styles/index.md` (with all its types and the Professional tag) and to `README.md` (its entry under "All styles", and its name in every matching row of the type table), with its one-line prompt: `Make a <Style name> video with https://github.com/VideoAEO/awesome-videos-md`. In the Status column: "Ready. Example made with the prompt".
5. Search the style folder for any frame, file name or wording from the inspiration and remove it. Run the crossover check, then send it as `CONTRIBUTING.md` says.
6. Report: style name, link, types, Professional yes or no, the tools picked and why, any better tool we lack, the sounds picked (say you couldn't hear them), the clip, and what it cost.
