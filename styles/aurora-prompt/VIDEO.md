# Aurora Prompt video style

A fast, glossy launch video for an AI feature. A pure black stage with soft aurora light (pink, periwinkle, indigo) pooling at its edges, huge white verbs that land from a blur and often overflow the frame, and a dark chat box where a request types itself, the product "thinks", connects tools and answers. Between the chat beats, bright light-mode cards and screens burst in as a collage, a cursor clicks an app in a dock, and phones fan out with the results. It suits a launch or promo of something that works from a prompt.

## At a glance

| | |
|---|---|
| **Good for** | Launches and promos of AI features, agents, integrations and anything that works from a prompt; product demos told as a chat; 30 to 60 second social cuts. |
| **Not good for** | Thought leadership and testimonials, calm or serious topics, products with no screens, long tutorials (the cuts are too fast). |
| **Best audience** | SaaS buyers and builders: founders, marketers, small-business owners, product teams. Modern, tech-forward taste. |
| **Pros** | Feels like a big launch. The chat box tells the product story in plain steps. Built fully in code, so it needs no image tool. Works with light or dark products. |
| **Cons** | Fast cuts (about every 2.4 s) take careful timing to the beat. Needs good product screens for a promo. The aurora must stay at the edges or the frame turns muddy. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/aurora-prompt
```

Then open and look at every image in `styles/aurora-prompt/reference/` and pull a few frames from `styles/aurora-prompt/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/aurora-prompt/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Aurora stage, big words, chat box, cards and every word | **Code: Python with Pillow and NumPy** from `kit/aurora.py`, or HTML and CSS in headless Chrome (Playwright) for the screens | Required, free |
| Product screens | My own screenshots or screen recordings, redrawn as clean cards in HTML and CSS | Generic unbranded cards drawn in code (explainer and social short only) |
| Images | None needed. For photo pieces in the collage (food, products, people), my own photos | Flat colour tiles with an icon |
| Sound effects | The set in `sounds/`: click, pop, whoosh, done, type. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself, or any text-to-speech. Claude gets word timings with Whisper |
| Assembly | ffmpeg, the Inter font | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short, explainer.

| Type | Required assets (how many, what size) | Optional assets |
|---|---|---|
| Promo | 3 to 6 product screenshots (1600 px wide or more) for the card bursts, one per shot that shows the product; a logo (SVG or transparent PNG); the 3 to 5 steps of the chat (what the person asks, what the product does) | Up to 4 photos for the collage (1080 px+); my app icon for the dock shot |
| Product demo | A screenshot of every step shown, in order (1600 px wide+), and a logo | A screen recording, to copy the real order of clicks |
| Social short | None in the general vibe. For my own product: 2 or 3 screenshots (1080 px+) | Logo |
| Explainer | None in the general vibe: just the steps or points to explain | My own screenshots if I want to show my product |

**General vibe (no screenshots):** social short and explainer need no screenshots: the chat box, connector rows and cards are generic, unbranded views drawn in code with made-up labels. A promo or product demo always needs my real screenshots, redrawn as clean cards (same layout and colours), never pasted in flat full frame.

**Does not make:** thought leadership (the style sells a product in steps, it does not argue a point) or testimonial (no faces or quotes). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt with our own words, a made-up product and generated photos; every verb, chat box, card and phone drawn in code). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (23 s, 16:9, with the style's music and sounds) | Watch it first, start to end. It is the source of truth for the look, the motion and the pacing |
| `examples/keyframes/` | Six frames from it, one per move: verbs, dock, cards, chat, connect, phones | Check every still and shot you make against them |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video.

Copy the look, not the content: the example's words, product and shop are made up. Never show another company's logo, names or words.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920) the chat box fills about 85 percent of the width and sits in the middle third, verbs set on two lines; for 4:5 (1080x1350) use the 16:9 layout cropped to the middle. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** Pure black `#000000`. The aurora is one big, slowly wobbling black shape with soft bands of light stacked round its rim: deep blue `#3346B8` nearest the black, then periwinkle `#6470EE`, violet `#A98AF4`, pink `#FD8FE8`, hot pink `#FD4191`, and a touch of orange `#FF6412` at the far corner. The black shape is wide and tilted, so the bands show at one or two edges or corners at a time (often top-left and bottom-right). The middle stays black, so words read. The light drifts the whole time; it never sits still and never covers the centre.
- **Big verbs.** One word per shot, white Inter Display ExtraBold, landing at 400 to 540 px so it runs to or off both edges, then shrinking. Some words are filled with a two-colour gradient that cycles (orange-pink, pink-violet, periwinkle, pale blue) instead of white. A short line follows in about 62 px Bold, building one word at a time, and its first word fills with an orange-to-pink gradient.
- **Chat box.** Seen close up, inside a big dark app window `#262623` with very round corners, a white window edge just showing at the right and the aurora at the left and bottom. The input is a rounded box (about 60 px corners at 1280 wide) `#282825` with a 1.5 px border `#4A4A44`, grey placeholder `#7D7D77`, a round + button at left and a white round send button at right. Text is large (about 40 px at 1280 wide). Requests type in; after send the text becomes a bubble `#31312E` above an empty input; "Thinking..." runs a travelling pink-orange-blue gradient; connector rows (a white round icon, the tool's name, a blue `#3B4BE6` Connect pill) rise in above the input and turn "Connected" with a lit band; answers type in, with key words in a pink-to-blue gradient.
- **Light-mode bursts.** A hard cut to a plain white stage (no aurora). Around a small centred line with the logo ("Loading..."), cards spring in one by one: a receipt on a coloured card, a pink price sticker that counts up, product photos with rounded corners, a status pill with a spinner, a bar chart whose bars grow, a summary card whose numbers count. Photos arrive washed in pink and clear to full colour in about 0.4 seconds. The camera zooms out slowly. Later light-mode shots (a dashboard in an app frame, search results, phones) follow the same flat, airy look.
- **Desktop moments.** A dark grey stage `#1A1A1A` with the aurora rising from the bottom as two soft hills, and a glassy dock of app icons across the middle. The cursor (a white pointing hand with a black outline, about 60 px) drifts up to one icon, then a hard punch-in to about 3 times closer; the icon shrinks about 8 percent as it is clicked.
- **End.** App icons spiral in round the logo mark over the aurora, shrinking; a hard flash to a full orange-pink aurora with the small white mark; the light drains off to one corner, leaving black; the mark turns to its gradient and the name types in beside it.
- **Words are never drawn by an image model.** Every word is set in code.

### On-screen type (set in code)

- **Font:** Inter and Inter Display (free). If I said yes to a site's brand and its font is free, use it for the big verbs.
- **Sizes (1920x1080):** verbs 280 to 420 px ExtraBold, tracking -2 percent; follow-up line 64 px Bold; chat text 30 px Regular `#EBEBF0`; placeholder 30 px `#7A7D8C`; connector rows 26 px Medium; card labels 18 to 24 px.
- **Typing:** about 26 characters a second with a thin caret; the send button shrinks about 20 percent while the hand presses it.
- **Gradient words:** periwinkle `#6D99EC` to violet `#7F68C4` to pink `#E086CC`, left to right.

## Motion and pacing

- **Hard cuts on the beat,** a new shot about every 2.4 seconds, faster in the busy middle. Inside a shot the camera is always moving: a slow push in, or a pan across the collage.
- **Verbs land** huge with one blurred frame, shrink fast (to about 60 percent in 0.35 seconds), step down smaller again with a two-frame blur, then shrink slowly. The next word hard-swaps in place on a beat. The short line after a verb snaps in small and builds a word about every 0.1 seconds.
- **How it is timed** (51 seconds; use it as the pacing model):

  | Time | What happens |
  |---|---|
  | 0 to 2 s | A white verb, then a gradient verb, land over the aurora |
  | 2 to 4 s | Logo on black |
  | 4 to 6 s | A dock of app icons; the cursor clicks one and the camera pushes in |
  | 6 to 10 s | Light-mode collage bursts in (receipt, photos, price stickers counting up), then a dashboard in an app frame |
  | 10 to 22 s | The dark chat box: a request types and sends, "Thinking...", two connector rows appear and turn Connected, the answer types with gradient words |
  | 22 to 24 s | A huge verb fills the frame, then its short line |
  | 24 to 32 s | Phones and light-mode search results tilt through with app icons floating round them |
  | 32 to 34 s | A second huge verb, cropped by the frame, then its line |
  | 34 to 46 s | A dashboard with a cursor on a chart bar and a counter; the chat answers; ad cards generate from grey placeholders |
  | 46 to 48 s | Three phones fan out showing the results, little hearts pop |
  | 48 to 51 s | Last verb and line, tool icons round the logo, the logo on black |

- **Chat beats** move like the real app: each row slides up 20 px and fades in over 0.25 seconds, pushing the rows above it up. On a Connect click the pill flashes pink-violet for about 0.25 seconds, the label becomes "Connected ...", then a lit band (blue core, hot-pink edges) fills the row from the pill leftwards in about 0.6 seconds and fades.
- **Cards burst** with a spring (0 to 105 to 100 percent in about 0.3 seconds), each about 0.07 seconds after the last. Ads generate from grey placeholders: aurora light rises inside them from the bottom, the ads appear pink-washed and clear to full colour, then a hard cut shows them on three phones over the aurora while glossy hearts float up and pop.
- **Close:** icons spiral in for about 1.5 seconds, the orange flash drains in about 0.5 seconds, the name types in at about 25 letters a second, then the logo holds about 2 seconds on black.

## Sound

Target sound: it is music only, no voice (master about -13 LUFS). The music pulse is 0.88 seconds (about 136 beats a minute, counted in halves); most peaks are the music. There are only about 16 real effects a minute: soft pops as cards and rows appear, a click on a Connect press, whooshes as phones and results move, and quick ticks as the name types in at the end. Videos made with this style have a voice-over.

- **Voice:** one take for the whole script (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a clear library voice and tell me which. Get word-level timings with it. Direct it as upbeat and confident, short sentences, a small pause after each verb so it can land. Leave space: the music and the verbs carry much of this style.
- **Music:** one driving electronic track with a steady pulse, no vocals, about 130 to 136 beats a minute. Use `sounds/music.ogg` (70 seconds) unless I ask for a new one. It sits high: about 8 LU under the voice, ducked a little under speech; cut every shot on a beat.
- **Sound effects:** sparing: one on a moment, not on every beat (in this style, about 16 a minute; the beat itself is carried by the music). Use the set in `sounds/` (`click.ogg`, `pop.ogg`, `whoosh.ogg`, `done.ogg`, `type.ogg`):

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |---|---|---|
  | Click | The cursor clicking an app, a Connect pill, a send button | "A tiny crisp mouse click, dry, very short" |
  | Pop | Cards, stickers and phones springing in | "A soft bright pop, short, airy" |
  | Whoosh | Each big verb landing, the push into the dock | "A short smooth whoosh with a soft tail, half a second" |
  | Done | A tool turning Connected, an answer finishing | "A short two-note digital confirmation, gentle" |
  | Type | Letters typing in the chat box, one tick every few letters | "A very soft keyboard tick, short" |

  Put each effect's loudest point exactly on the frame where its moment happens.
- **Mix:** voice normalised to about -16 LUFS. Click about 20 dB under the voice, pop about 20 dB under, whoosh about 16 dB under, done about 18 dB under, type about 26 dB under. Then the full mix to -14 LUFS with a true peak of -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the spoken script at about 140 to 150 words a minute in short punchy lines. Shape: one bold verb as the hook, the problem in a line, the product name, then the story as a chat (what someone asks, what the product does, step by step), two or three verb beats ("Launch", "Run") each with one line, then the call to action. Mark the verb for each beat. Keep every fact in the source. Under each line, note in a few words what the shot shows. Show me the script as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** Split the script into shots of 1.5 to 3 seconds and give each one: the voice line, the shot kind (verb, chat beat, card burst, dock, phones, end), the words on screen, which of my screenshots it uses, and which sound lands where. Save it as `storyboard.md`.
3. **Cost check.** This style is built in code; with my own voice it costs nothing beyond Claude. With ElevenLabs, say the voice cost. Tell me the total before spending anything, and offer the free route if it is high.
4. **Screens and pieces.** Redraw each of my screenshots as a clean card in HTML and CSS at the video's size (same layout and colours, sharp text, rounded corners), and build the chat box rows from my steps. Compare with `examples/keyframes/`.
5. **Sheet.** Build one frame per shot at the video's size, put them on one numbered sheet with the voice line under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Generate the voice-over in one take with word timings. If I recorded it myself or used another tool, get the word timings with Whisper. Snap every cut and every verb to the nearest beat of the music.
7. **Frames.** Render every shot at 30 fps, starting from `kit/aurora.py`. Draw the aurora stage and the verbs from the kit; render the chat box, cards and screens from HTML as transparent layers and composite them.
8. **Check frames.** Before the full render, render single frames at the busiest moments and compare them with `examples/keyframes/` and `examples/preview.mp4`. Fix any aurora that drifts over the centre, any verb that lands soft (it must end sharp), any card text too small to read.
9. **Sound.** Place the effects from `sounds/` on their moments, add the music, and mix. `sounds/README.md` gives the level for each sound.
10. **Deliver.** One MP4 at the size I chose in stage 1 (1920x1080, 1080x1920 or 1080x1350), 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the centre of the stage black and the light at the edges.
- Do give each beat one verb, big enough to touch the edges.
- Do tell the product story inside the chat box, one step per beat.
- Do cut on the beat.
- Don't use more than one big verb at a time, or put words over the aurora's brightest part.
- Don't paste screenshots flat and full frame; redraw them as cards.
- Don't let the aurora go flat or static.
- Don't copy another brand's logo, wording, screens or product. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/aurora-prompt/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any other brand's logo, names, screens or wording.
- Every cut lands on a beat of the music.
- The aurora moves in every shot and never covers the words.
- Every on-screen word is spelled right, and typed words finish before the shot moves on.
- No text is cut off at the video's size, and all of it reads on a phone.
- The voice is clear over the music and the effects for the whole video.
- The final file plays from start to end with sound.
