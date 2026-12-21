# Linen Focus video style

A calm, editorial product demo on a warm linen page, in one continuous take. Sentences assemble word by word, each word dropping in on its own slightly offset baseline before they settle into one line, one word in a terracotta accent. The product's light screens rise out of the page; the camera glides in on the one part that matters while everything else fades to a ghost, and a big headline sits over the faded screen as a cursor pulls out a chart slice or toggles a switch. It suits a feature demo or integration launch.

## At a glance

| | |
|---|---|
| **Good for** | Product demos and feature or integration launches that walk through 3 to 5 moments in an app; promos for light-mode software; explainers that show one tool at work. |
| **Not good for** | Thought leadership with no product, testimonials, dark-mode products, loud hype edits, social hooks under 15 seconds. |
| **Best audience** | Software buyers who want to see the product: marketing, sales and ops teams, SaaS users. Calm, editorial taste. |
| **Pros** | Very clear: one thing in focus at a time, the rest ghosted. No hard cuts, so it feels premium. Built in code around real screens. |
| **Cons** | Needs good light-mode screenshots for every moment. The continuous camera and ghosting take careful planning. Quiet look can feel slow on a feed. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/linen-focus
```

Then watch `styles/linen-focus/examples/preview.mp4`, look at the key frames in `styles/linen-focus/examples/keyframes/` and pull a few more frames from the video, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/linen-focus/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full spoken script from my content and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with voice, on-screen words, sound effects and music, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.

## Recommended tools

| Job | Best result | If you don't have it (free) |
|---|---|---|
| The agent | **Claude** (Claude Code, on the strongest model you have) | Required |
| Screens, ghosting, cursor, every word | **Code: HTML and CSS in headless Chrome** (Playwright), redrawing my screens as layers the camera can glide over | Required, free |
| Page, word drops and compositing | **Code: Python with Pillow and NumPy** from `kit/linen.py` | Required, free |
| Sound effects | The set in `sounds/`: click, pop, whoosh, toggle. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Lexend and a free serif (Newsreader) for the greeting line | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** product demo, promo, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Product demo | A light-mode screenshot of every moment shown, in order (1600 px wide+), at least 4; a logo (SVG or transparent PNG) | A screen recording of the flow; real numbers for any chart |
| Promo | 3 to 5 light-mode screenshots (1600 px wide+), one per moment; a logo | A partner logo for a joint end card |
| Explainer | None in the general vibe: the steps as short lines | My own screenshots if I want to show my product |

**General vibe (no screenshots):** an explainer can use generic, unbranded light screens drawn in code (a chat box, a bar chart, a pie, a flow chart) with made-up labels. A product demo or promo always needs my real light-mode screens, redrawn as layers.

**Does not make:** thought leadership and social short (it needs screens and time to glide) or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, rebuilt in code with our own words and a made-up analytics tool. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (29.5 s, 16:9, with music and sound, no voice) | Watch it first. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move: `01` a sentence landing on uneven baselines, `02` a push in on a switch with the rest ghosted, `03` a prompt card typing, `04` a headline over a ghosted dashboard with one chart sharp, `05` a picked donut slice with a label chip, `06` a node graph drawing in | Check every frame you make against them |
| `kit/` | Working drawing code for the signature move (see `kit/README.md`) | Start your frames from it |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a frame. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never show another company's product, logo or screens unless they are mine to show.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the headline sits in the top third and one screen part fills the lower two thirds; for 4:5 (1080x1350) use the 16:9 layout cropped to the middle. Sizes below are for 1920x1080.
- **Page.** Warm linen `#F8F3EE`, flat, no texture, no shadow on the page itself. Screens sit right on it, white `#FDFDFA` with a hairline `#E6E2DD` border and a very soft shadow.
- **Sentences.** Lexend Regular, about 60 px, near-black `#1F1E1C`, one word in terracotta `#D9482F`. Each word arrives on its own baseline (up to about 45 px above or below, some a little left or right) and then all settle onto one line.
- **Greeting.** Above a chat box, one serif line (Newsreader about 44 px, dark grey) with a small terracotta asterisk-like mark beside it. Use my own mark or a simple shape, never another brand's.
- **Focus and ghosting.** One part of the screen (a menu, a chart, an input) is sharp and full strength; the rest of the screen fades to about 25 percent and softens with a 2 px blur. A two-line headline sits over the ghosted area: Lexend Medium about 50 px, then a bigger Lexend SemiBold second line (about 75 px) offset to the right. Its words arrive one by one, about 0.085 s apart.
- **Charts.** Soft blues `#7FB6EE`, a pie in blue, violet, coral and peach, a flow chart in teal, green, orange and pink. A cursor pulls one slice out with a label chip.
- **Cursor.** A plain black arrow, about 28 px, moving in smooth curves.
- **End.** The linen page with my logo centred (beside a partner's, divided by a thin line, if it is a joint launch).
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Lexend (free) for sentences, headlines and the UI; Newsreader (free) only for the greeting line.
- **Sizes (1920x1080):** sentences about 60 px Regular; headlines about 50 px Medium (first line) and 75 px SemiBold (second line); UI text 15 to 20 px; chip labels about 16 px Medium.
- **Typing:** prompts type at about 25 characters a second with a caret.

## Motion and pacing

- **One continuous take, no hard cuts.** The camera glides, pushes in and pulls back across one big linen page; new screens rise into it and old ones fade out.
- **Word drops:** each word fades in while dropping about 26 px onto its offset baseline, 0.067 seconds (two frames) after the last; after the sentence is in, all words slide together onto one line in about 0.3 seconds. When the next sentence comes, the old words lift away one by one while the new ones drop in around them.
- **How it is timed** (37 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 5 s | Two sentences assemble word by word on offset baselines and settle; a small mark arrives at the end |
  | 5 to 9 s | The greeting and a chat box rise; push in on the tools menu; a toggle switches on |
  | 9 to 12 s | A long request types into the box |
  | 12 to 15 s | Pull back: the answer thread builds with a bar chart and a pie beside it |
  | 15 to 18 s | Ghosting: a headline over the faded screen; the cursor hovers a bar |
  | 18 to 22 s | A new headline; the cursor pulls a pie slice out with a label chip |
  | 22 to 27 s | A third headline over a flow chart; the cursor follows a flow |
  | 28 to 34 s | Prompt cards stack up with small coloured labels, each typing a request |
  | 34 to 36 s | The closing sentence assembles on offset baselines |
  | 36 to 37 s | Logo (and partner logo) on linen |

- **Ghosting** fades the rest of the screen over about 0.45 seconds while the camera pushes in on the focused part (pushes in are about 0.4 to 0.45 s, eased in and out).
- **Toggles and slices** move with a small spring (0.25 seconds).

## Sound

Target sound: a calm music bed (about 103 BPM) at -15.7 LUFS with no voice-over, and about 14 soft effects in 37 seconds, mostly in the first nine (whooshes on sentence swaps and camera glides, small ticks as parts land). Videos made with this style have a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as calm and clear, a little warm, like a product lead showing a feature.
- **Music:** one calm, light piano and synth bed, no vocals. Use `sounds/music.ogg` (60 seconds) unless I ask for a new one. About 12 LU under the voice; it stays in the background.
- **Sound effects:** sparse and soft, one every 1 to 3 seconds, on the moments the UI changes (the style's peaks are few and gentle). Use the set in `sounds/` (`click.ogg`, `pop.ogg`, `whoosh.ogg`, `toggle.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Click | The cursor clicking, a send button | "A tiny soft click, dry" |
  | Pop | A screen part or label chip arriving, a slice pulling out | "A soft muted pop, short" |
  | Whoosh | The camera gliding to the next moment | "A very soft airy whoosh, half a second" |
  | Toggle | A switch turning on | "A small soft switch click" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Click about 22 dB under the voice, pop about 22 dB under, whoosh about 20 dB under, toggle about 22 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 130 words a minute. Shape: an opening sentence (it assembles on screen word by word), what the product now does, then three to five moments, each one headline ("See ... / Get ... / Take action ...") tied to one screen part, then a closing sentence and the call to action. Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into moments of 3 to 5 seconds and give each one: the voice line, the screen and the part in focus, the headline, what the cursor does, how the camera glides to the next moment, and the sounds. Save it as `storyboard.md`.
3. **Cost check.** All code. With my own voice it costs nothing beyond Claude. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Redraw each of my screenshots in HTML and CSS as layers (the part in focus separate from the rest), at the video's size, with real labels only where the camera focuses. Compare with `examples/keyframes/`.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Start each moment on the first word of its line.
7. **Frames.** Render every shot at 30 fps, starting from `kit/linen.py`. Render screens from HTML as transparent layers and composite them on the linen page in Python, with the camera move and ghosting; draw sentences from the kit.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `examples/keyframes/`. Fix any hard cut, any screen text that is unreadable where the camera focuses, any ghosted area that is still distracting.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep one thing in focus and ghost the rest.
- Do let sentences assemble on offset baselines, then settle.
- Do keep it one continuous take.
- Do use one accent colour, for one word only.
- Don't use dark mode or saturated backgrounds.
- Don't show a whole screen sharp for long; push in on the part that matters.
- Don't use another brand's mark for the greeting.
- Don't copy another brand's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/linen-focus/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's logo, names, screens or wording.
- There is no hard cut anywhere.
- In every moment, exactly one part of the screen is sharp and the rest is ghosted.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
