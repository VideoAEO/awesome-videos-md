# Pinned Press video style

Real photos fill the frame, each with a small paper name tag and two or three short lines stuck on top. Newspaper clippings flick faster and faster round one word that never moves. White lines draw over a photo, cut paper slides up in layers, and prints pile up until they cover the page. Then one big serif name sits alone on white while small strips swap beside it.

## At a glance

| | |
|---|---|
| **Good for** | Launch films, customer stories and year-in-review videos, 30 to 40 seconds, when you have good quotes and a mix of photos. |
| **Not good for** | Step-by-step tutorials, or anything that needs a long explanation. |
| **Best audience** | People who already know the problem and trust other users more than adverts: software, app and consumer brand buyers. |
| **Pros** | Feels human and funny. Made with free tools, and quick to change: swap a photo or a quote and draw it again. |
| **Cons** | Only as good as your photos and quotes, and you need permission to use both. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/pinned-press
```

Then open and look at every image in `styles/pinned-press/reference/` and pull a few frames from `styles/pinned-press/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/pinned-press/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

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
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**) | Required |
| Every frame | Web pages filmed in **Chrome** with Playwright, starting from `kit/` | Required, free |
| Paper, grain and photo colour | **Python** with NumPy, SciPy and Pillow (`kit/prep.py`). The textures are already made in `kit/tex/` | Required, free |
| Photos | Your own, or real ones from your customers | Public-domain or free-licence photos (Wikimedia Commons, Unsplash, Pexels). Check each photo's licence |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, or record the script yourself |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** promo.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, 12 to 30 photos I may use (1920 px wide or more), and 5 to 10 short quotes from real customers, with their permission and the name to show | A logo, small portraits for the name tags, real press headlines you have permission to show |

**General vibe (no photos or quotes):** use free-licence photos, and lines written as the product's own voice with no person's name on them. Never invent a customer or a quote for a real product.

**Does not make:** product demo, explainer, thought leadership, social short, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up street-by-street weather service called "Nimbury". The people, quotes and headlines in it are made up too. Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (33 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments halfway through a move | The target for how far each move has got mid-shot |
| `kit/` | The code for every scene | Start from this code. Swap the photos and words; keep the timing and the paper |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, photos and words, not our weather service.

## Look

- **Frame.** 16:9, 1920x1080, 30 frames a second. For 9:16, use taller photos, keep the notes in the middle third, and put the strip above the name instead of beside it.
- **Page.** Near-white `#FBFAFA`. It carries the clippings, the prints and the name.
- **Photos.** Real, slightly odd, mixed: wide views, close-ups, animals, objects, one or two in black and white. Colour slightly muted, light grain that changes 12 times a second.
- **Notes.** Pale paper `#EFEEED` with faint creases, square corners, almost no shadow. A name tag with a round picture sits above two or three short lines. The left edges are out of step by about 50 to 170 px. Keep them off faces.
- **Clippings.** Each one has its own paper colour, its own newspaper-style font and its own layout. Make some plain, one reversed white on black, one with a border, one ringed in red pencil, one marked in yellow. Headlines look slightly broken up, like real print.
- **Cut paper.** Flat red, ochre, blue and cream sheets with real grain and a soft shadow on the top edge.
- **Drawn lines.** Pure white, 3.5 to 5 px, no glow. They trace something real in the photo.

### On-screen type (set in code)

- **Name:** Source Serif 4 Medium, about 196 px, near-black, tight spacing.
- **Notes:** Inter Medium, about 45 px, on a strip about 105 px tall.
- **Name tag:** Inter SemiBold about 29 px, then the place or job in grey at about 25 px.
- **Clippings:** a different free newspaper-style font each time. All the fonts we used are in `kit/fonts/`.

## Motion and pacing

- **Notes:** the tag pops on 0.4 seconds after the cut, with no fade. The lines come two or three words at a time, about 0.12 seconds apart. The photo can change just before the last line; the notes stay where they are.
- **Drawn lines:** each takes about 0.6 seconds, fast then slow. A new one starts every 0.1 seconds. The photo stays still.
- **Clippings:** the first holds 0.5 seconds, the last about 0.12. One word stays in exactly the same place and at the same width, about 640 px. The clipping shrinks with every cut until only the word is left. About 18 cuts from 12 clippings.
- **Cut paper:** each sheet rises in 0.3 seconds and slows as it lands. The next starts 0.1 seconds later. The name tag waits for the last one.
- **Pile:** a new print about every 0.08 seconds, mostly from the middle outwards, one big print last. Each starts 5% too big for one or two frames. The camera pushes in 16% over 2 seconds.
- **Name:** slides right in 0.4 seconds and then never moves. The first strip beside it holds 1 second, then they get quicker, down to about 0.4 seconds. The last holds 1 second. Each strip is tilted by under one degree.
- **Pacing:** 1 to 3 seconds a photo, hard cuts, scene changes on the beat, 30 to 40 seconds in all. End on the name alone and hold it.

## Sound

Music only in our example. No sound effects.

- **Music:** a live, steady bass and guitar track at about 120 beats a minute. Use `sounds/music.ogg` unless I ask for a new one. One beat of it is 0.4907 seconds; every scene length in `kit/pp.js` is a whole number of beats.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take, ElevenLabs public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, default settings, normal speed, with the music about 14 dB quieter than it.
- **Mix:** about -14.5 LUFS, true peak about -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Quotes and headlines.** There is usually no voice, so the script is a list: which quote goes on which photo, the one word the clippings turn round, the lines on the strips and the ending. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Prepare the photos** with `kit/prep.py` as the pattern: 1920 px wide or more, slightly muted, black not quite black.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Stills.** Draw one or two frames per scene with `python3 cap.py film out 1.5,4,8`. Check that no note covers a face and that the drawn lines sit on the photo.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Time it.** If the music changed, set `BT` in `pp.js` to the length of one beat, so scenes still change on the beat.
7. **Draw** every frame: `python3 cap.py film frames` (about a minute for 33 seconds on four processor cores).
8. **Join** the frames and the music with `kit/finish.sh`.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pin one word and keep it in exactly the same place while everything round it changes.
- Do keep notes short. Two or three lines, one thought.
- Do let real people talk. Use quotes you have permission to use.
- Do mix photo types: wide views, close-ups, animals, objects, black and white.
- Do cut on the beat, and get faster towards the end of a run.
- Do leave the name alone on a white page after the busy parts.
- Don't fade or slide the notes in. They snap on.
- Don't round the corners of the notes or add heavy shadows.
- Don't make up quotes for a real product. Ours are invented because the product is.
- Don't use a real newspaper's name, logo or headline without permission.
- Don't give every clipping the same font. The change is the point.
- Don't use photos you don't have the right to use.
- Don't copy the example's weather service, words or name. Copy the look.

## Style values

```yaml
style: Pinned Press
format: 16:9, 1920x1080, 30 fps
colour:
  page: "#FBFAFA"
  note: "#EFEEED"            # faint creases, square corners
  ink: "#111012"
  newsprint: "#E4DFD5"       # vary it from clipping to clipping
  marker: "#E3C45F"          # once or twice
  cut-paper: ["#D9482F", "#E2A94A", "#5F93A8", "#24485A", "#E9E2CF"]
type:
  name: { font: Source Serif 4, weight: 500, size: 196px }
  notes: { font: Inter, weight: 500, size: 45px, strip: 105px tall }
  tag: { font: Inter, weight: 600, size: 29px, picture: 82px circle }
  clippings: a different free newspaper font each time
notes: { in: snap, words: 2-3 at a time every 0.12s, stagger: 50-170px }
clippings: { hold: 0.5s down to 0.12s, pinned word: 640px wide and never moves, crop: shrinks every cut }
drawn-lines: { weight: 3.5-5px, colour: white, draw: 0.6s ease-out, stagger: 0.1s }
cut-paper: { rise: 0.3s ease-out, stagger: 0.1s }
pile: { new print: about every 0.08s, landing: 105% for 1-2 frames, push: 16% over 2s }
strips: { hold: 1s down to 0.4s and 1s on the last, tilt: under 1 degree }
photo: { slow push in: 1% a second, grain: light, changes 12 times a second, colour: slightly muted }
pacing: { photos: 1-3s, cuts: hard, on the beat, total: 30-40s }
sound:
  music: live, steady, about 120 bpm
  sfx: none in our example; quiet paper clicks on the cuts are optional
  master: { loudness: -14.5 LUFS, true-peak: -1.5dB }
voice: none
```
