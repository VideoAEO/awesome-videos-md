# Frosted Icon video style

A light, airy product teaser on a pale lavender-white page. One or two words at a time arrive big and soft, settle sharp, then shrink away into the distance, key words in a soft blue gradient beside plain near-black words. Then one frosted-glass icon (a folder, in the inspiration) drops into the line between two words, a hand cursor taps it, and the camera dives into a tilted white app window. Quiet, clean and premium. It suits a short feature or launch teaser built on a three-word promise.

## At a glance

| | |
|---|---|
| **Good for** | Short feature teasers and launch promos (5 to 30 seconds) built on a few words: "Turn X into Y. Any Z. Instantly." App store and landing page loops. Social shorts with one promise. |
| **Not good for** | Thought leadership, long explainers and testimonials: it carries only a few words at a time and has no room for an argument or a quote. Dark, loud or playful brands. |
| **Best audience** | Buyers of modern software and AI tools: product and marketing teams, founders, design-aware users. Calm, premium taste. |
| **Pros** | Feels expensive with very little: white space, two blues and one glass object. Words are easy to read. Short to make and short to watch. |
| **Cons** | The frosted glass icon needs an image tool to look truly glassy (code glass is flatter). Too quiet for a hype launch. Gets thin past about 30 seconds without product screens. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/frosted-icon
```

Then open and look at every image in `styles/frosted-icon/reference/` and pull a few frames from `styles/frosted-icon/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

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
| Every word, number, card and UI piece | **Code: HTML and CSS in headless Chrome** (Playwright or Puppeteer), or Python with Pillow | Required, free |
| Frosted glass 3D icon | **OpenArt** (or a similar image generator): one frosted glass icon on white (a folder, a document, a speech bubble), then cut out | A glass card drawn in code (CSS backdrop blur, white highlight, soft shadow). Flatter: the video loses the thick refracting glass edge |
| Icon motion | **Code**: the cut-out icon floats and tilts slightly with CSS 3D, plus a light sweep | Free |
| Product panel | My product screenshot or a generic panel built in code | Free |
| Sound effects | The set in `sounds/`: pop, click, whoosh, shimmer. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, and the free font named under "Look" | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, social short, product demo (short), explainer (short).

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | A logo (SVG or transparent PNG). One to three product screenshots, light mode, 1600 px wide or more, one per panel the camera pushes into | Brand blue; the one object the icon should be (folder, document, chat bubble) |
| Product demo | A screenshot of every step shown (light mode, 1600 px wide+) and a logo. Keep it to three or four steps | A screen recording of the flow |
| Social short | None in general vibe | A logo; one screenshot to end on |
| Explainer | None in general vibe | Own screenshots; a logo |

**General vibe (no screenshots):** Social short and explainer need no screenshots: the camera pushes into a generic, unbranded white panel built in code (a search bar, three grey rows, a blue button). Promo and product demo always need my real screenshots.

**Does not make:** thought leadership (too few words on screen to make an argument) and testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

This style was drawn from an inspiration video, which is kept here so you can see the look, motion, pace and sound for yourself. `reference/stills/`, `reference/avoid/` and an example made with this prompt come later.

| Folder | What is in it | How to use it |
|--------|---------------|---------------|
| `examples/preview.mp4` | The inspiration video this style was drawn from (5.7 second teaser, 16:9, 736x414, 30 fps, silent) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six key frames, one per scene: "Turn Books" (0.3 s), "Audio" alone in blue (1.0 s), "Any language" (2.5 s), the glass folder between "Any language" and "Instantly" (3.5 s), the cursor tapping the folder as the camera pushes in (4.5 s), the white panel (5.0 s) | Check every still and shot you make against them |
| `reference/inspiration/` | 11 frames across the whole video, named by their time in seconds | The target for colours, shapes, light and layout |
| `reference/frames/` | 3 frames with words on screen | The target for type: size, weight, placement and how few words there are |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content. The inspiration video belongs to someone else: never use its logo, wordmark, names, words, figures, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** Made for 16:9, 1920x1080. Words sit on one line across the middle. For 9:16 (1080x1920) stack the words: one word per line, the icon between two lines, the panel filling about 85 percent of the width. For 4:5 (1080x1350) keep one line of up to two words, icon below. Sizes below are for 1920x1080; scale them to the short side.
- **Page.** A pale lavender-white `#F8F7FE`, flat, nothing else. Very faint white glow behind the icon. Never pure white, never a gradient across the whole frame.
- **Two kinds of word.** Key words in a soft blue gradient, `#3A7BDC` to `#8AB9F7` left to right. Plain words in near-black `#0E1022` (not grey). A line mixes them: "Turn" blue, "Books" grey.
- **The icon.** One frosted glass object, about a third of the frame height (about 330 px at 1080p), turned about 4 degrees clockwise: blue-tinted glass `#AACAF5` with a thick bright edge, a soft inner shadow, white paper sheets peeking out, a small white label. It floats between two words on the line and casts a soft blue shadow.
- **The cursor.** A white hand pointer with a thin dark outline, about 44 px, that taps the icon once (a small press, a white ring).
- **The panel.** After the tap, a white app window with 16 px corners and a thin blue rim `#6C9BEC`, tilted back about 40 degrees with its top half fading into the page. It swings up from a thin line behind the icon. My screenshot sits inside it, or soft stacked white cards.
- **Corner wordmark.** My logo small and grey in the top left (about 40 px tall, 50 percent opacity) the whole time.
- **Words are never drawn by the image model.** Every word on screen is set in code. Image prompts must ask for no text.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts), Regular for grey words, Medium for blue words. If I said yes to a site's brand and its font is free, use that.
- **Size:** at 1920x1080, about 120 px for a two-word line, about 155 px for a single word alone, about 96 px on the line that holds the icon. Never more than three words on screen.
- **Arrival:** a new word starts about twice its final size, lightly blurred, and eases down to sharp in about 0.5 seconds (a second word joining a line starts only a little large). **Leaving:** the line shrinks to about 40 percent and blurs in about 0.35 seconds, fading only in the last two frames; the next word arrives on the same frame.

## Motion and pacing

- **One beat at a time.** A new beat about every second (0.95 to 1.15 s). While a line holds it keeps shrinking slowly (10 to 25 percent a second), as if the camera pulls back.
- **The slide.** On the beat before the icon, the line slides left (about 0.7 s, ease in and out); on its fastest frame the blue word turns near-black, a new blue word appears on the right, and the icon grows into the gap from 70 percent in 0.33 s.
- **The tap.** The cursor appears below the icon's corner and glides up onto it in 0.25 s, then taps (the icon dips to 90 percent around the cursor and comes back, 0.33 s). The words turn grey, blur and fade where they are (0.2 s; they do not slide away), the camera pushes in on the cursor point (icon 1.5x in 0.27 s), the icon tips back as the window swings up behind it, and it sinks into the window as a soft white card (about 0.7 s in all).
- **No hard cuts.** Every change is a blur, a push or a slide.
- **How the inspiration is timed** (5.7 seconds, the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 0.97 s | "Turn" in blue, "Books" in near-black joins at 0.2 s; the line shrinks away |
  | 0.97 to 2.1 s | "Audio" alone, larger, blue; arrives big and soft, shrinks away |
  | 2.1 to 3.05 s | "Any" in blue, "language" joins at 2.5 s, the line slides left |
  | 3.05 to 4.3 s | "Any language" (now near-black), the glass folder, "Instantly" in blue, on one line; the cursor glides in at 3.67 s and taps at 3.97 s |
  | 4.3 to 5.7 s | Words fade, the camera pushes in on the folder, a tilted white window swings up, the folder sinks into it as stacked soft cards |

## Sound

I could not listen to the inspiration's audio. What is below comes from its loudness peaks matched to the frames, and the sounds in `sounds/` were picked by their descriptions and levels, not by ear.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as calm and warm, unhurried. Many videos in this style work with no voice at all, words and music only: ask me in stage 1 whether I want a voice.
- **Music:** one light, bright electronic bed, no vocals. The inspiration is silent, so the music and sounds were picked for its calm, airy look. Use `sounds/music.ogg` unless I ask for a new one. Keep it soft: about 14 LU under the voice.
- **Sound effects:** a few small sounds, each on the exact frame of the thing it marks. Use the set in `sounds/` (`pop.ogg`, `click.ogg`, `whoosh.ogg`, `shimmer.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Pop | A key word arriving, the icon landing on the line | "A soft round digital bong, gentle, very short" |
  | Click | The cursor tapping the icon | "A tiny clean mouse click" |
  | Whoosh | The push through the icon into the panel | "A short soft airy swish" |
  | Shimmer | The light sweep across the glass icon | "A small glassy chime, bright, short" |

- **Mix:** voice normalised to about -16 LUFS. Pop about 22 dB under, click about 20 dB under, whoosh about 18 dB under, shimmer about 24 dB under (under the voice). Then the full mix to -14 LUFS with a true peak of -1.5 dB. With no voice, set the music to about -16 LUFS and keep the effects at the same distance under it.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the on-screen words first: a three-part promise of one to three words per part ("Turn books / Audio / Any language / Instantly"), then, if I want a voice, a short voice line under each part, about 130 words a minute. Keep every fact in the source. Under each part, note the word colours (blue or grey) and when the icon and the tap come. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the words into beats of 0.5 to 0.8 seconds. For each beat give: the words and their colours, the icon's place, the camera move, and which sound lands. End with the tap and the push into the panel. Save it as `storyboard.md`.
3. **Cost check.** Say which tools you will use and which free fallbacks. Look up the current credit cost of any paid tool, tell me the total, and offer the free route if it is high.
4. **Glass icon.** Generate the icon on plain white, then cut it out with rembg. Give two frames from `reference/inspiration/` to the image tool as a style reference. Use this prompt, changing only the object:

   > A single frosted glass 3D icon of [OBJECT, e.g. a folder holding white paper sheets], soft blue tinted glass, thick bright refracting edges, gentle inner glow, soft blue shadow, clean studio light, centred on a plain white background. No text, no letters, no logos.

   Regenerate any that looks plastic, has text or a busy background.
5. **Sheet.** Build one frame per shot at the video's size with the words on, put them on one sheet, numbered, with the voice line and the transition under each, and three frames from `reference/inspiration/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings (skip if I chose no voice). If I recorded it myself or used another tool, get the word timings with Whisper. Work out when each shot starts and nudge the changes onto the nearest beat of the music.
7. **Frames.** Build the video at 30 fps in HTML and CSS rendered frame by frame (or start from `kit/frosted.py` for the page, words and blur-in). Composite the icon as a transparent layer with a slow 3D float and one light sweep. Render the panel push as a CSS 3D move.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `reference/`. Fix any word that is soft or blurred after it settles, any colour other than the page, two blues, grey and white, any word that wraps at the video's size.
9. **Sound.** Place the effects from `sounds/` on their frames, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the page empty: words, one icon, one cursor.
- Do use blue only for key words.
- Do let each word blur up and settle before the next.
- Do push into the panel at the end, never cut to it.
- Don't put more than three words on screen at once.
- Don't add a second icon or any illustration.
- Don't use dark backgrounds, bold colour fields or heavy shadows.
- Don't copy the inspiration's wordmark or words. Copy the look.

## Checks

Before you call the video done:

- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without the inspiration's logo, names, words or figures.
- Each word settles fully sharp before the next arrives.
- The icon looks like glass (refracting edge, inner glow), not flat plastic.
- The tap and the push read in one smooth move.
- Every on-screen word is spelled right, and no text is cut off at the video's size.
- The voice (if any) is clear over the music and effects for the whole video.
- The final file plays from start to end with sound.
