# Blush Glass video style

A soft, editorial use-case film that shows one real job done end to end with AI. A blush-pink gradient stage, frosted white glass pills and cards, a big friendly pointer cursor: a headline line types with a little sparkle, a payment notification slides in, a map and a listing card float by, then a glass prompt bar types the whole request and a big round send button is pressed. A dark "generating" card glows, and the results arrive: full-bleed footage framed in rounded corners, a website in a browser frame with an italic serif caption, three tall phone clips side by side, a contact card, a chat thread where the result gets sent. It closes on the two logos and one last prompt. It suits any "here is what you can now do with our tool" story.

## At a glance

| | |
|---|---|
| **Good for** | Use-case promos for AI tools and integrations, partner or launch announcements ("X now works with Y"), product demos of one workflow from request to result, social cuts of the same, 30 to 60 seconds. |
| **Not good for** | Thought leadership, testimonials, abstract brand films, anything without a real end result to show. |
| **Best audience** | Small business owners, marketers, agents and solo operators who want a job done for them: real estate, e-commerce, local services, creators. |
| **Pros** | Warm and friendly, never techy. The glass pieces and type are built in code, so they're cheap and sharp. Makes one workflow very easy to follow. |
| **Cons** | Needs good result footage (photos, clips, a site) to land; the generated results are the hero. Frosted glass is heavier to render than flat cards. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/blush-glass
```

Then open the key frames in `styles/blush-glass/examples/keyframes/` and pull a few frames from `styles/blush-glass/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/blush-glass/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| Glass pills, cards, notifications, chat, cursor and every word | **Code: HTML and CSS in headless Chrome** (real `backdrop-filter` blur), or Python with Pillow starting from `kit/blush.py` | Required, free |
| Result footage (rooms, products, people) | My own photos and clips of the real thing. For an explainer, **OpenArt** image-to-video for slow, photoreal camera moves (an interior walk-through, a product turning) | My photos with a slow push in code, which loses the walk-through feel |
| Phone-format clips | My own vertical clips, or **OpenArt** image-to-video in 9:16 | My vertical photos with a slow push |
| A website or page shown in a browser frame | My own site, screen recorded while scrolling | Required for a promo |
| Sound effects | The set in `sounds/`: typing, click, whoosh, sent, ping. Included, free to use | Already included. With **ElevenLabs** connected you can ask for custom ones from the prompts under "Sound" |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record it yourself, or no voice (the example has none) |
| Assembly | ffmpeg, Inter and Instrument Serif (both free, Google Fonts) | Free |

Only Claude and the free tools are required. The paid tools make it look better; a missing one is never a reason to stop.

Setup and costs are in `tools.md`.

## Video type and assets

**Types:** promo, product demo, explainer, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | 6 to 12 result photos or clips (1920 px wide+; 2 or 3 of them vertical 1080x1920), a screen recording of the result page or site (1920x1080), a logo (and the partner's logo if it is a partnership), the request as a user would type it | A real notification or message the result led to; brand colours |
| Product demo | A screen recording or screenshot of each step from request to result (1920x1080), the result itself, a logo | The real chat or email the result was sent in |
| Explainer | None in the general vibe: results are generated example footage, the site is a simple generic page built in code | My own results, a logo |
| Social short | None in the general vibe. For my own product: 3 to 5 result clips (vertical works best) and a logo | Logo |

**General vibe (no screenshots):** an explainer or social short needs no screenshots: the prompt bar, notifications, cards and chat are plain, unbranded pieces built in code, the site is a generic page, and result footage is generated examples. A promo or product demo always needs my real results and screens.

**Does not make:** thought leadership or testimonial (it always shows one job done by a product, and no one speaks to camera). Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style (rebuilt in code with our own words, a made-up AI helper ("Fernlight"), a made-up florist ("Marlow Flowers") and photos we generated with OpenArt). Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|------|------------|---------------|
| `examples/preview.mp4` | Our own example (27.8 s, 16:9, with music) | Watch it first: the blush stage, the white glass, the typing trail, the send press and the calm results are the style. Pull a frame every fifth of a second around each move to see the timing |
| `examples/keyframes/` | Six frames from it, one per move | Check every still and shot against them: stage colour, glass, cursor size, type, captions, how little is on screen |

The video in `examples/preview.mp4` is the source of truth. The key frames are supporting context: look at them whenever you make or judge a still or a shot. Where a key frame and the video differ, go by the video. The timings in "Motion and pacing" below are the pacing model.

Copy the look, not the content: the example's words and names are made up. Never use another company's logo, wordmark, product name, lines, screens, footage, music or sounds in my video, and never use its frames as images in my video.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9, 1920x1080. For 9:16 (1080x1920), the prompt bar sits at 90 percent of the width in the middle, browser frames become phone frames, and the three phone clips become one at a time. For 4:5 (1080x1350), the 16:9 layout cropped to the middle. Sizes below are for 1920x1080; scale them to the short side.
- **Stage.** A soft blush gradient: warm blush `#D8B5AD` in the corners fading to misty white `#EDEBED` in the middle, slowly breathing. It sits behind every interface shot and shows around the edges of framed footage. If I said yes to a site's brand, keep the stage soft and pale, tinted toward its warmest colour.
- **Frosted glass.** Pills and cards are white glass: the stage blurred behind, tinted about 85 percent white, a thin white rim, a long soft warm shadow. Pills are fully round; cards have 24 px corners.
- **The prompt bar.** A wide glass pill (about 70 percent of the width) with a plus on the left, the request in dark text, and a round orange-red send button `#D2553A` with a white arrow on the right. It is the hero of the film.
- **The cursor.** A big white pointer with a dark outline (about 64 px tall), moving on smooth curves and pressing with a small squash.
- **Footage.** Full-bleed or inside rounded frames (24 px corners) on the stage; browser frames are simple white bars with three dots and a URL pill. Footage is calm and photoreal: slow walk-throughs, sunlight, real rooms or products.
- **Captions.** Over footage, two short lines in an italic serif, white with a faint shadow, bottom left, like a magazine caption.
- **The dark card.** Once, a near-black card `#1C1C1C` with a soft green-yellow glow `#C8E64A` in one corner and a glowing pill reading "Generating" with a spinner. It is the only dark thing in the film.
- **Close.** The two logos side by side with a small "x" between them on the stage, then a smaller prompt bar under them with a next request.
- **Words are never drawn by an image model.** Every word on screen is set in code.

### On-screen type (set in code)

- **Fonts:** Inter (free) for the interface: Regular for text, Medium for labels; Instrument Serif Italic (free, Google Fonts) for captions and the opening headline's highlighted words. If I said yes to a site's brand and its fonts are free, use those.
- **Sizes (1920x1080):** the opening headline about 72 px, with one phrase in the send colour; the request in the prompt bar about 30 px; notifications and cards about 20 to 24 px; captions about 54 px.

## Motion and pacing

- **Smooth and continuous:** a new beat every 2 to 4 seconds; the camera often slides or pushes instead of cutting.
- **How the style is timed** (62 seconds; use it as the pacing model):

  | Time | What happens |
  |------|--------------|
  | 0 to 2 s | Two logos with an "x"; a headline line types with small sparkle marks |
  | 2 to 4 s | A new headline types; a payment notification slides up under it |
  | 4 to 10 s | A map with a drawn area, then a listing card with photos floats in and blurs away |
  | 10 to 16 s | The glass pill grows, the request types, the camera pushes in on the send button, the cursor presses it |
  | 16 to 18 s | The dark "generating" card with a glowing star |
  | 18 to 28 s | Result footage: two clips side by side, then full-bleed slow walk-throughs |
  | 28 to 38 s | A wipe reveals a website in a browser frame; it scrolls, with italic serif captions |
  | 38 to 41 s | "Generating" pill on the dark card again |
  | 41 to 49 s | Three tall phone clips side by side, the middle one playing, the others faded |
  | 49 to 51 s | A contact card in glass |
  | 51 to 55 s | A chat thread: the result is sent, a reply, "Message sent" |
  | 55 to 62 s | An empty glass prompt, the logos, a next request typing |

- **The pill** slides in from the left edge out of a short motion blur (about 0.15 seconds). The request types fast, about 65 letters a second, and the newest 8 to 10 letters arrive in the send colour before settling to dark ink. Photos join the pill as small thumbnails, then a quick whip pan (about 0.2 seconds, heavy motion blur) lands the camera on the send button, its arrow turns from right to up over 0.3 seconds, and the cursor presses it with a small squash.
- **Headline typing:** about 30 letters a second, the newest 4 to 6 letters in the send colour, a little burst of four-point sparkles at the typing head; one word gets a send-colour box behind it for about a second. The two logos blur upward and shrink in 0.2 seconds to make room.
- **Notifications and cards** slide up 30 px and fade in over 0.4 seconds; they leave with a blur.
- **Cuts** are rare: mostly slides, pushes, blurs and one curved wipe (a big circle sweeping across the frame in about 0.7 seconds, a soft lime glow riding its edge) into the website.
- **Site captions** change every 2.5 to 3 seconds with a 0.3 second cross-fade.

## Sound

Measured from the reference audio: music-led and loud (about -11 LUFS), a relaxed lo-fi bed at about 71 BPM, no voice. Only about 6 sound effects a minute stand clear of the music (9 to 12 dB over it), and all are soft whooshes or low hits on transitions: the curved wipe, the site's section changes, the phone clips. Typing and clicks sit under the music, not on top.

- **Voice:** one take for the whole script, so the pacing flows (ElevenLabs if connected; otherwise my own recording or another text-to-speech). With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default voice settings, normal speed (never slowed down). Tell me which voice you are using when you show the script, and use a different one if I name it. If that voice is not available, pick a warm, clear library voice and tell me which. Direct it as warm, easy and a little excited, like telling a friend about a shortcut. By default, ask me whether I want a voice: the style also works with music only.
- **Music:** one relaxed lo-fi hip hop bed, soft drums, warm keys, no vocals. Use `sounds/music.ogg` (75 seconds) unless I ask for a new one. With no voice, about -16 LUFS; with a voice, about 12 LU under it.
- **Sound effects:** small and soft. Use the set in `sounds/`:

  | Sound | Use it for | Prompt (only for custom sounds with ElevenLabs) |
  |-------|-----------|--------|
  | Typing | The headline and the request typing (cut to length) | "Soft, quick laptop typing, close, gentle" |
  | Click | The cursor pressing send, a card being picked | "A soft rounded click" |
  | Whoosh | Slides, the curved wipe, cards blurring away | "A short soft air swish" |
  | Sent | A message sent, a result arriving | "A short bright two-note confirmation, gentle" |
  | Ping | The payment notification, a reply arriving | "A soft single notification ping, warm" |

- **Mix:** keep effects sparse (about 6 a minute) and soft; typing and clicks just under the music, whooshes on transitions about 9 to 12 dB over the bed at their peak. With a voice, effects 16 to 22 dB under it. Full mix to -14 LUFS, true peak -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Script.** Write the film as one job from start to finish: a headline (who it is for and the win), the moment of need (a notification or a listing), the request as a user would type it (one sentence), what comes back (three to five results, each with a two-line caption where footage needs one), how it is sent, the close. Keep every fact from my source. If I want a voice, one short spoken line per beat at about 140 words a minute. Show it as plain text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shot list.** One row per beat: what is on screen, which asset (mine or generated), the move, the length, the caption, the sound. Save it as `storyboard.md`. Check that every result shot has a real asset or a planned generated clip.
3. **Cost check.** Generated footage costs credits per clip; say how many and the total, and offer to use only my photos.
4. **Footage.** For generated results, start from a photo and use image-to-video with this prompt, changing only the subject:

   > Slow, smooth handheld walk-through of [SUBJECT, e.g. a bright minimalist bedroom with sea views], soft natural sunlight, calm, photoreal, editorial real estate film, gentle camera drift. No text, no logos, no people looking at camera.

5. **Sheet.** One frame per beat, numbered, with its caption and move under each, and three frames from `examples/keyframes/` beside them. Show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Frames.** Build interface shots in HTML and CSS with real backdrop blur (or `kit/blush.py`), at 30 fps; place footage in rounded frames on the stage; set captions in Instrument Serif Italic.
7. **Check frames.** Compare with `examples/keyframes/` and the example video: glass is readable, the stage shows round the edges, the cursor is crisp.
8. **Sound.** Place the effects from `sounds/`, add the music, mix as above.
9. **Deliver.** One MP4 at the size I chose in stage 1, 30 fps, H.264, AAC audio. Tell me what it cost and anything that does not match the storyboard.

## Do's and don'ts

- Do keep the blush stage soft and pale, and the glass white and readable.
- Do follow one job from request to result to sent.
- Do let the camera slide and push instead of cutting.
- Do set captions in the italic serif, short, bottom left.
- Don't use dark mode except the one "generating" card.
- Don't fill the frame with interface: one pill or card at a time.
- Don't use stock-looking footage with people posing at camera.
- Don't copy any real company's logos, requests, listings, names or footage. Copy the look.

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/blush-glass/) again and compare: every move in your video matches its clip there, and the frames look like the same series.
- Nothing shakes: settled text is pixel-identical 0.4 s apart; on every push in, zoom or pan, words grow or slide smoothly frame by frame; the cursor and icons are clean (see "Nothing ever shakes" in `playbook.md`).
- Three frames from your video match every point in "Look" and look like the same series as `examples/keyframes/`, without any real company's logos, listings or footage.
- The request in the prompt bar reads in full before the send press.
- Every caption is two short lines and readable on a phone.
- Every result shown is mine or a clearly generic generated example.
- Every on-screen word is spelled right and no text is cut off at the video's size.
- The final file plays from start to end with sound.
