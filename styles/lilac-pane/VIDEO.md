# Lilac Pane video style

A calm launch film for an AI product, in soft lilac light. Words blur in one at a time over a violet glow, a big four-point sparkle shrinks into a prompt bar, a customer's message types into a chat and the agent ticks off its jobs one card at a time. Then frosted glass floats over warm room photos while a white pill slides between channels, and it ends on a dark stage with a thin, glowing name.

## At a glance

| | |
|---|---|
| **Good for** | Launches and feature videos for AI assistants, chat, booking and support tools, 25 to 45 seconds. |
| **Not good for** | Tutorials, talking-head videos and anything that needs long text on screen. |
| **Best audience** | Buyers of AI and software tools, on a home page, LinkedIn or a launch post. |
| **Pros** | Calm, modern and clearly "AI" without robots or circuits. Needs only a few room photos; every screen is drawn in code, so text stays sharp. |
| **Cons** | Needs an image tool or good free interior photos. The soft look can feel slow if the steps run long. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/lilac-pane
```

Then open and look at every image in `styles/lilac-pane/reference/` and pull a few frames from `styles/lilac-pane/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/lilac-pane/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Glow, sparkle, words, chat, cards, glass and the name | **Code: HTML and CSS in headless Chrome** (Playwright), starting from `kit/` | Required, free |
| Room photos and card photos | **OpenArt** (Nano Banana 2) or another image tool: about six stills | Free calm interior photos (such as Unsplash) |
| Sound effects | The set in `sounds/`: tick, swish, click, glint, glitch. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have. Claude gets word timings with Whisper |
| Assembly | ffmpeg, Python with OpenCV, the Inter and Outfit fonts (in `kit/fonts/`) | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop. Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), one real job the product does from question to done, the channels it works in, two brand colours | 2 to 4 screenshots (1600 px wide or more) for the ring of cards |
| Explainer | None in the general vibe: the question, the answer and the steps, drawn as clean made-up screens | A logo, 1 or 2 screenshots |
| Social short | None in the general vibe | A logo |

**General vibe (no screenshots):** the prompt bar, chat card, step cards and glass panels are drawn fresh in code with plain wording. Never show made-up figures as if they were real ones about my product. A promo always needs my real job and channels; redraw my screens as clean panels so the text stays sharp.

**Does not make:** product demo (only one job, never a full walkthrough), thought leadership or testimonial (no faces). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up AI front desk for music schools called "Tunebrook". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (27 s, 16:9, with the style's music and sounds) | Watch it first, start to end. Pull a frame every half second to see how each move builds |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every still and shot you make against them |
| `reference/frames/` | Five frames of moves caught halfway | The target for the sparkle trail, the star shrinking, the message lifting, the pixel wipe and the tab slide |
| `kit/` | The code for all seven moves, with the photos | Start from this code. Change the words, photos and screens; keep the timing and easing |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my story and my product, not our music school.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 and 4:5, stack the chat card and steps full width, keep the ring to three cards and the glass panel in the middle third. Sizes below are for 1920x1080; scale them to the short side.
- **Four stages take turns.** Night navy `#07061C` with an indigo glow `#2B2BB8`; lilac (`#6F6CF4` to `#7B5CF2` to `#A06AF4`) with a soft pink-white arc of light `#FFD6EC`; a near-white stage `#F4F5FC` with soft pink and blue glows; and warm beige room photos under frosted glass.
- **The sparkle.** A four-point star with curved sides, blue `#3A6BFF` to violet `#8A5CF6`. Small with a thin trail on navy, huge when it turns into the prompt bar, and the icon of the product everywhere after.
- **Prompt bar and chat.** White, fully rounded, soft shadow. Suggestion chips in a row under the bar.
- **Step cards.** White cards with a violet line icon in a pale violet square, a gradient check on the right, a thin progress bar above.
- **Frosted glass.** White at about 52% with a 26 px blur, a white rim and a soft shadow, over a calm room photo. Channel tabs sit above it in a dark see-through pill, the active one in solid white.
- **The ring.** Photo cards and small white app cards on a turning 3D ring; the front card is about 1.4 times its neighbours.
- **Colour jobs.** Blue and violet only mark key words, the sparkle, the Send button and checks. Everything else is ink `#16152B` and grey `#6E6C88`. If I said yes to a site's brand, swap the blue and violet for my pair and keep the lilac or tint it toward them.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Font:** Inter (free, Google Fonts), Regular and Medium only. Never bold.
- **Word cards:** about 96 px, white, tracking about -0.025 em, one short line.
- **Prompt and chat:** 30 to 36 px, ink, key words in blue or violet.
- **Step titles:** about 40 px Medium; the working line under them in grey.
- **Product name:** Outfit Light, about 155 px, white on navy, built from sliced strips.

## Motion and pacing

- **Things blur in rather than slide in.** Each word goes from a 14 px blur to sharp in about 0.3 seconds, 0.2 seconds apart.
- **Open:** on navy, the name types at about 0.05 seconds a letter; each new letter starts blue and settles white. A small sparkle with a thin trail loops round the words the whole time.
- **Whip:** a scene leaves with a fast sideways slide and heavy blur in 0.1 to 0.2 seconds, and the next one arrives the same way.
- **Sparkle to prompt bar:** a pale disc wipes the screen, a huge gradient star spins in and shrinks to icon size in about 0.7 seconds, and the white bar grows out of it in about 0.3. The placeholder types fast (about 50 letters a second); chips pop in 0.06 seconds apart with a small overshoot.
- **Message:** the camera stays wide on the chat card. The message types at about 45 letters a second with key words landing in colour; Send turns blue to violet and dips as it is pressed; the message lifts into the thread out of a blur in about 0.4 seconds, then the reply dots bounce.
- **Steps:** a job card lands every 0.7 seconds out of a blur, its working line types, the result line appears, a check pops in at about 0.5 seconds, and it slides back into the stack as the progress bar fills. Keep it under about seven seconds. It leaves with a pixel wipe: violet squares cover the screen in about 0.5 seconds.
- **Glass:** the panel rises from 0.9 of its size with a violet flash in about 0.45 seconds. The tab pill slides to the next channel in about 0.35 seconds, the room photo behind swaps, and each channel's messages, events or notes build 0.1 to 0.3 seconds apart.
- **Ring:** frosted blank cards pop up 0.06 seconds apart and fill with photos and screens; the ring turns one card every 0.6 seconds, each turn taking about 0.4, with motion blur.
- **End:** the name builds from six sliced strips that step into line, a sparkle lands on it, one short line blurs in under it and a soft glow passes over the name.
- **Between scenes:** the old scene pushes in and softens for 0.2 seconds while the next one fades up. Hard cuts only where a wipe already covers the join.
- **Pacing:** a new idea every 2 to 7 seconds. Open on short word cards, spend the long middle on the product doing one job (prompt, message, steps), move quickly through the channels under glass, end on the name. 25 to 45 seconds in all.

## Sound

Our example has music and about 40 small hits a minute (the style runs 40 to 80).

- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. Tell me which voice you are using when you show the script. Keep it light and friendly.
- **Music:** upbeat electronic, 150 to 175 beats a minute (or half that), no vocals. Use `sounds/music.ogg` (34 seconds) unless I ask for a new one. With a voice, keep it about 14 dB quieter than the voice.
- **Sound effects:** small and soft. Almost every card, chip, word and tab gets one.

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|------------|-------------------------------------------------|
  | Tick | Words, chips, cards and checks landing | "A tiny soft high interface tick, very short" |
  | Swish | Whips, panels rising, tab slides, the pixel wipe | "A short soft airy swish, no tone" |
  | Click | The Send press | "A soft dry button click" |
  | Glint | The sparkle landing | "A tiny bright glass glint, soft" |
  | Glitch | The name's strips stepping in | "A very short soft digital glitch" |

- **Mix:** about -16 LUFS, true peak -1.5 dB or lower. Ticks sit well under the music; the Send click is the loudest hit.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as: a hello with the product name, one short line of what it does, one real question a customer would type, the steps the product takes to answer it (four or five, two to five words each), the channels it works in with one short message in each, and a closing line under the name. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per shot: navy, lilac, pale or glass; the words; what moves; the length; the sound. Save it as `storyboard.md`.
3. **Cost check.** Count the stills, give me the credits for each and the total, and wait. Do not spend any before I say yes.
4. **Stills.** Two calm room photos for the glass and four card photos for the ring. Use this prompt for a room, changing only the part in brackets:

   > Bright calm interior photograph, [ROOM, e.g. a small music studio with a white grand piano], warm beige and cream tones, soft daylight from a window, wide shot at eye level, open space in the middle of the frame, minimal and tidy. No text, no people, no logos.

5. **Sheet.** One frame per shot, numbered, with the words set in code, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Moves.** Adapt the pages in `kit/`: `open`, `prompt`, `typing`, `steps`, `glass`, `ring`, `close`. Each draws one exact moment with `render(t)`; the timings are in arrays at the top. Look at a few stills of each before rendering all of it.
7. **Voice,** if there is one, in one take with word timings. Fit the holds to it.
8. **Render and join** with `cap.py` and `assemble.py` (see `kit/README.md`), then place the effects.
9. **Deliver.** One MP4 at the size I chose, 30 fps, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick one blue and one violet and use them only for key words, the sparkle, Send and checks.
- Do blur words in one at a time instead of sliding them.
- Do show the product doing one real job from start to finish: ask, answer, steps, done.
- Do put frosted glass over warm, calm room photos.
- Do give every card, chip and tab its own small tick or swish.
- Do end on a dark stage with the name built from sliced strips and one short line under it.
- Don't use bold type. Regular and Medium keep it calm.
- Don't fill the glass with text. Two or three items a channel is plenty.
- Don't let the steps run past about seven seconds.
- Don't use loud whooshes. The sounds are small and soft.
- Don't copy the example's music school, messages or name. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/lilac-pane/) again and compare: every move in your video matches its clip there.
- Settled words don't shake or drift (see "Nothing ever shakes" in `playbook.md`).
- Every chat, card and tab label reads at phone size.
- Blue and violet appear only on key words, the sparkle, Send and checks.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right, and every figure about my product came from me.
- The final file plays from start to end with sound.
