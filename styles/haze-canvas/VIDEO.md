# Haze Canvas video style

A bright, design-tool launch film where you watch a page being made. A pale lilac, sky and mint haze floats behind everything; a ring of photos and objects orbits a single word; then a design editor opens and a small black dot with two tiny white eyes (the AI helper) works through it like a person: it selects a headline and a thin blue frame with square handles snaps around it, types a request into a floating prompt chip, and the page changes. Big editorial type gets restyled, pictures get swapped and tinted, a palette of colour cards fans out, a site builds, and new pages fly past. It closes on the logo on the haze. It suits a launch or demo of any tool where you make or edit something visual.

## At a glance

| | |
|---|---|
| **Good for** | Launches and demos of design, website, content and creative tools; "make it with AI" features; agency or studio reels, 45 to 90 seconds. |
| **Not good for** | Thought leadership, testimonials, products with no visual output, very short hooks under about 20 seconds. |
| **Best audience** | Designers, marketers, founders and small businesses who build sites, pages or brand content. |
| **Pros** | Shows the product doing real work, step by step, and the editorial pages look rich. The haze, selection frames, chips and cursor are built in code and cheap to change. |
| **Cons** | Needs a lot of good-looking example pages and pictures; the before and after must both look designed. Many layers to build. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/haze-canvas
```

Then open and look at every image in `styles/haze-canvas/reference/` and pull a few frames from `styles/haze-canvas/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/haze-canvas/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The editor, selection frames, prompt chips, palettes, cursor and every word | **Code: HTML, CSS and JavaScript in headless Chrome** (real layout and text editing), or Python with Pillow starting from `kit/haze.py` | Required, free |
| Example pages being edited | My own pages or designs, rebuilt as HTML so they can change live | Required for a promo |
| Editorial pictures (product shots, portraits, objects) | My own pictures. For an explainer, **OpenArt** (or a similar image generator) for editorial photos and cut-out objects that match | Plain colour blocks and simple shapes, which loses the magazine feel |
| The orbiting ring of objects | Cut-out pictures moved in code on an ellipse; **Blender** only if an object must turn in true 3D | Free in code |
| Sound effects | The set in `sounds/`: click, pop, whoosh, scroll, rise. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record it yourself, or no voice (the style has none) |
| Assembly | ffmpeg, Inter and one free display face for the pages | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Screenshots or recordings of the editor (1920x1080), 3 to 5 example pages or designs made with the product (1920 px wide+), 8 to 15 pictures used on them (1600 px+), a logo, the requests a user would type | Brand colours and fonts; the real feature names for the chips |
| Product demo | A screen recording or screenshot of each step (1920x1080), the page before and after, a logo | The real request text for each step |
| Explainer | None in the general vibe: the editor and pages are generic, built in code, with generated editorial pictures | My own pages, a logo |
| Social short | None in the general vibe. For my own product: 2 or 3 before-and-after pages (1080 px+) and a logo | Logo |

**General vibe (no screenshots):** an explainer or social short needs no screenshots: the editor is a plain, unbranded canvas with a toolbar, and the pages are generic editorial layouts built in code with generated pictures. A promo or product demo always needs my real editor and pages.

**Does not make:** thought leadership or testimonial (it always shows something visual being made, and has no faces speaking). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt with our own words, a made-up page builder and pictures we generated). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (26 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per scene | Check every still and shot you make against them |
| `reference/frames/` | Five frames with words on screen | The target for type: size, weight, position and how few words there are |
| `kit/` | The drawing code | Start from this code. Adapt it; do not start from scratch |

The video in `examples/preview.mp4` is the source of truth for the look. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920), show the page as a phone-width layout filling 90 percent of the width; chips and palettes sit in the lower third. For 4:5 (1080x1350), the 16:9 layout cropped to the middle. Sizes below are for 1920x1080; scale them to the short side.
- **The haze.** Three or four huge blurred colour blobs drifting on near-white: sky `#B7D3F2`, lilac `#D8DFF9`, mint `#ECFFF1` on `#F3F6FB`. Never a hard edge. It sits behind the editor and every floating piece, and opens and closes the film. If I said yes to a site's brand, use pale tints of its colours.
- **The editor.** A white canvas with a thin top toolbar of small grey icons and, on the right, a narrow panel of options. It floats on the haze with a soft shadow, or fills the frame when the camera pushes in.
- **Selection frame.** A 2 px blue `#3B6CF6` frame with eight small white square handles and a small blue tag above the top-left corner ("Heading", "Image", "Section"). It snaps around whatever is about to change.
- **Prompt chip.** A small white card with 12 px corners, a soft shadow, a request in dark text and a small round blue send button. It floats near the selection. The very first request sits in a bigger frosted-glass panel (white at about 55%, a thin white edge) holding a white input and a blue button. Option lists ("Regenerate", "Remove background", "Auto enhance") stack as small white pills beside a picture.
- **The helper dot.** A black dot `#111111`, about 26 px, with two tiny white eyes and a faint shadow, moving like a person: quick moves, small pauses, a tiny squash on click, a soft motion streak when it flies. While it works it turns into a glowing blue-lilac orb, then back. The person's own clicks use a small plain black arrow pointer.
- **Pages.** Editorial layouts: huge display type (often all capitals, tightly set, mixing two weights or a decorative face), cut-out product photos, portraits, strong colour blocks (cobalt, green, orange, red). They look designed, never like templates.
- **Palette cards.** Once, a row of tall rounded colour cards (about 18 px corners) slides sideways across a full-bleed picture, one of them showing "Aa" for the font.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Interface:** Inter (free) Regular and Medium, 18 to 24 px, dark `#111111`.
- **Page headlines:** a free display face suited to the page (for example Anton, Archivo Black, Playfair Display or Space Grotesk), 120 to 260 px, set tight. If I said yes to a site's brand and its fonts are free, use those on the pages.
- **The opening line and logo:** Inter Regular about 48 px, dark grey on the haze.

## Motion and pacing

- **Busy but smooth:** something changes every 1.5 to 3 seconds, and the camera glides, pushes and pans across the editor rather than cutting. Hard cuts only between big sections.
- **How it is timed** (86 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 4 s | A short line on the haze, then the product name |
  | 4 to 8 s | A ring of photos and cut-out objects orbits one word |
  | 8 to 14 s | A prompt box with a button; the black dot clicks; the haze blurs to white |
  | 14 to 22 s | An editor opens on a product page; the dot selects a section and types a request |
  | 22 to 31 s | The page restyles: huge editorial type, cut-out products, option pills beside a picture |
  | 31 to 35 s | "+ Add" on an empty canvas; a video slots in |
  | 35 to 44 s | A beauty page: headline restyled with a font list, a portrait edited with sliders |
  | 44 to 56 s | A new picture generated, tinted with a slider, more versions in a row, a full-bleed picture changed by a request |
  | 56 to 66 s | Palette cards fan out; a page restyles to the new brand; "THE CLUB" builds in layers |
  | 66 to 72 s | "Generate element" chip; a widget is made |
  | 72 to 81 s | A site with big type; an animation menu; a page flies off |
  | 81 to 86 s | Objects fly over the haze; the logo |

- **Selection frames** draw on clockwise in 0.3 to 0.6 seconds, then the handles and tag pop in.
- **Chips** spring in (90 to 100 percent scale, 0.25 to 0.3 s) and type at about 28 letters a second; the page change starts the moment the send button is pressed.
- **Page changes** wash the whole page into a lilac and mint blur, then rebuild piece by piece out of it (type sliding in, pictures scaling up), about 2.5 seconds in all. Font swaps are hard cuts about 0.2 seconds apart.
- **The ring** of about 25 pieces fills in over about 0.9 seconds, then turns slowly (about 20 degrees a second) on an ellipse; nearer objects are bigger and sharper, far ones softer.

## Sound

Target sound: about -14 LUFS, music-led (a funky groove near 140 BPM), no voice. Sound effects are sparse, about 10 a minute and often fewer: soft swishes on page changes and when the dot flies, a crisp tick on each send, and a bright double sparkle on the logo. Most sit 10 to 14 dB above the music.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as upbeat and confident, like a designer showing off a shortcut. By default, ask me whether I want a voice: the style also works with music only.
- **Music:** one funky, upbeat groove with a clear beat, no vocals. Use `sounds/music.ogg` (66 seconds) unless I ask for a new one. With no voice, about -16 LUFS; with a voice, about 10 LU under it.
- **Sound effects:** a small interface sound on every action. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Click | The dot clicking, a send button pressed | "A tiny crisp click, dry" |
  | Pop | A selection frame snapping on, chips and cards springing in | "A soft short pop, friendly" |
  | Whoosh | Page changes, pages flying off, the camera gliding | "A short soft air swish" |
  | Scroll | Scrolling a site or a list | "A soft fast scroll wheel ticking, short" |
  | Rise | A new picture or element generating | "A short bright rising shimmer" |

- **Mix:** with music only, effects peak a little above the music on the moments they mark; with a voice, keep them 16 to 22 dB under the voice. Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the film as a run of edits: an opening line, the product name, then four to eight actions, each with what is selected, the request typed (one short sentence) and what changes, then the close. Keep every fact from my source. If I want a voice, one short spoken line per action at about 140 words a minute. Show it as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per action: the page, the selection, the request, the before and after, the camera move, the length, the sound. Save it as `storyboard.md`. Check that every page has its pictures.
3. **Cost check.** Generated editorial pictures cost credits each; say how many and the total, and offer to use only my pictures.
4. **Pictures.** For generated ones, use this prompt, changing only the subject:

   > Editorial magazine photograph of [SUBJECT, e.g. a bright orange climbing carabiner, cut out], studio light, crisp, rich colour, clean background, fashion and design magazine style. No text, no letters, no logos.

5. **Sheet.** One frame per action showing the after state with the selection frame and chip, numbered, with the request under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Frames.** Build the editor and pages in HTML and CSS so the type and pictures can change live, render at 30 fps, and composite over the haze from `kit/haze.py`. Move the dot on eased curves with short pauses before each click.
7. **Check frames.** Compare with `examples/keyframes/` and `reference/frames/`: selection frames sit exactly on their element, chip text is readable, pages look designed.
8. **Sound.** Place the effects from `sounds/`, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the haze pale and soft behind everything.
- Do show every change as select, ask, change, with the blue frame and the chip.
- Do move the black dot like a real person.
- Do make the pages look like a magazine, with big type and strong pictures.
- Don't use a normal arrow cursor or a dark editor.
- Don't let a change happen without a visible action that caused it.
- Don't crowd the editor with panels.
- Don't copy another brand's logo, pages, pictures, brands or names. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/haze-canvas/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's logo, pages or pictures.
- Every selection frame sits exactly on its element, with handles on its corners and edges.
- Every request reads in full before the change happens.
- Every on-screen word is spelled right and no text is cut off at the video's size.
- The final file plays from start to end with sound.
