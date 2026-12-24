# Jelly Lens video style

A short line lands on a black screen, one word in blue. A clip drops into a glowing request card and someone types what they want. The card frays into a drifting mesh of tiny dots, swells into a thick slab of clear glass, and the changed picture is inside it, stretched and folded at the edge. The lens fills the screen. The same subject comes back in new materials, a tall bar of glass turns summer into winter, and a wall of small lenses slides past before the name lands.

## At a glance

| | |
|---|---|
| **Good for** | Launches and feature videos for AI tools, editors, design apps and anything that turns one thing into another, 30 to 60 seconds. |
| **Not good for** | Tutorials, interviews, products with nothing visual to show. |
| **Best audience** | New and current users, on a product page, YouTube, X or LinkedIn. |
| **Pros** | The glass and the words are drawn in code: no paid image or video tool. Few words, so it works in any market. |
| **Cons** | Only as good as the pictures inside the glass. Pictures made in Blender are slow to render with no graphics card. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/jelly-lens
```

Then open and look at every image in `styles/jelly-lens/reference/` and pull a few frames from `styles/jelly-lens/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/jelly-lens/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page for the moves. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the full script from my content, as short on-screen lines and typed requests (add a spoken script only if I asked for a voice) and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, music and the voice if I asked for one, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**: it writes the glass effect and models the pictures) | Required |
| Glass, melting card, words | **Google Chrome** filming a web page, through Playwright, starting from `kit/` | Required, free |
| Pictures inside the glass | My product's real results, as clips or stills | Simple scenes modelled in **Blender** through Python (`pip install bpy`), as in `kit/scenes.py` (general vibe only) |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | No voice, record the script yourself, or use any text-to-speech you have |
| Assembly | ffmpeg; the Figtree font | Free |

No image or video model is needed. Only Claude and the free tools are required. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name, a logo (SVG, or PNG 1000 px wide or more), two to four before-and-after results (clips or stills, 1920x1080 or more), and the real words someone types to get each one | A screenshot of the real input box |
| Product demo | The same, plus a screenshot of the real input box (2000 px wide or more) | A short screen recording |
| Social short | Product name, one before-and-after result, one request | A logo |

**General vibe (no product files):** a social short can use made-up pictures. Never present a made-up result, button or feature as if it were mine.

**Does not make:** tutorial, testimonial, talking head. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up app called "Marzelby". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, with the music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six frames caught mid-move | The target for the landing words, the thrown clip, the melt, the beads, the growing lens and the squeeze |
| `kit/` | The code for the lens, the scenes, the pictures and the join | Start from this code. Swap the words and pictures; keep the glass and the timing |

Where a key frame and `examples/preview.mp4` differ, go by the video.

Copy the look, not the content: use my product, my words and my pictures, not our plane.

## Look

- **Frame.** The size I chose in stage 1. The kit is laid out at 1280x720 and filmed at 1.5 times that, so 1920x1080. For another shape, change the page size in `kit/film.html`, the `720` and `1280` in `kit/jl.js`, and the viewport in `kit/cap.py`. For 9:16, make the card and lens taller than wide and set big lines on three rows.
- **Black.** Pure `#000000` behind the words, the card and the lens. No gradient, no floor, no reflection below.
- **The request card.** A rounded card a little over half the frame wide. Nearly black inside, with a navy glow along the top and a bright blue lower edge, as if lit from inside. It holds the typed line at the top, the clips as small rounded pictures at the bottom left, and one white button at the bottom right. If my product has its own input box, copy that layout instead.
- **The lens.** A thick slab of clear glass about three quarters of the frame wide, with round corners and sides that curve in slightly while the corners flare out. In the middle the picture is plain and sharp. Near the edge it stretches outward, then folds back on itself in a thin band. Thin white highlights run along the rim. No tint, no coloured outline.
- **The melt.** One patch of the card's edge frays into a mesh of tiny round dots, bent by slow waves. The patch travels round the edge and the glass heals behind it.
- **The frosted card.** The same card in white frosted glass, only when it sits on top of a picture.
- **Pictures.** Bright, simple and saturated, with one subject in the middle that never changes. Few small details, because the edge turns them to mush.
- **Words and interface are never drawn by an image model.** They are set in code.

### On-screen type (set in code)

- **Big lines:** Figtree Medium, about 138 px at 1080p, tight spacing, white, centred. Two to six words. At most one word in blue.
- **Typed request:** Figtree Regular, about 61 px at 1080p, on the card.
- **Close-up typing:** Figtree Regular, about 115 px at 1080p, one row that runs off the screen.
- **Name:** Figtree Medium, about 132 px at 1080p, once, with one short line under it.

## Motion and pacing

- **Words land:** each word appears at 1.3 times its size and shrinks to size in about 0.3 seconds, fast then slow. The next starts 0.12 to 0.17 seconds later. The blue word wipes in from left to right. The whole line keeps shrinking very slowly.
- **Clip into card:** the full screen clip becomes a rounded card in 0.3 seconds, a hand flings it away in 0.6 seconds with a tilt, the request card lands from 1.5 times its size, and the clip drops into its corner and pops.
- **Typing:** 18 to 26 letters a second, with no cursor.
- **Card to lens:** the fray starts about 1 second in, the words blur out in 0.3 seconds, teal mist fills the card, the picture sharpens in 0.7 seconds as the shape grows. The patch takes about 2 seconds to travel round the edge. Then the lens fills the screen in 0.3 seconds.
- **New materials:** the next picture grows out of the middle as a lens and fills the screen in 0.3 seconds. Hold a little over a second. The subject stays in the same place and keeps turning across the change.
- **Squeeze:** a full screen picture pulls in to a lens in 0.15 to 0.25 seconds, and the frosted card lands on it.
- **Glass bar:** a tall bar sweeps across, swings back and leaves, in about 2.3 seconds. Both sides show the same frame.
- **Wall:** four columns drift in opposite directions, about a tenth of the frame height a second. One lens swells to fill the screen in 0.4 seconds while it plays.
- **Flashes:** once per film, four to ten full screen pictures, 0.13 to 0.16 seconds each.
- **Pacing:** words 1.5 to 2 seconds, card to lens 5 to 6 seconds, 30 to 60 seconds in all. Put the cuts on the beat.

## Sound

- **Music:** a bright dance track at about 120 beats a minute. Use `sounds/music.ogg` unless I ask for a new one.
- **Sound effects:** none in our example.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take for the whole script. With ElevenLabs, use the public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, on the newest model the account has, default settings, normal speed. With a voice, keep the music about 14 dB quieter than it.
- **Mix:** about -14 LUFS, true peak -1.5 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Write it as on-screen text only: an opening pair of lines, one request per result, a line before each group, the name and one closing line. Two to seven words each. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Pictures.** Use my results. Check that before and after line up, with the subject in the same place. If something is missing, ask me before you model anything.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one. If you need Blender, time one frame of each scene and tell me the render time.
4. **Stills.** Film one still per scene at full size with `kit/cap.py`.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Test the moves.** Film six frames of the melt and three of every other scene. Check that the picture bends only near the edge and nothing important sits there.
7. **Film** every scene with `kit/cap.py`.
8. **Join** the scenes with the music under them, and the voice if there is one. `kit/assemble.py` rebuilds our own example only: before you use it, set the scene names and lengths in `LEN`, the loops and stills in `MOVES`, `KF` and `REF`, and the picture size with `SIZE=1920:1080`. It adds music and repeats it if the film is longer, but it has no voice step, so mix the voice in with ffmpeg.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do say the request in plain words first, then show the result.
- Do keep one subject in every picture, in the same place.
- Do bend the picture hard at the glass edge.
- Do move the frayed patch around the edge.
- Do keep one blue word at most in a line.
- Don't tint the glass or add a coloured outline.
- Don't put anything but black behind a lens you hold on. Only a new picture growing over the old one may cover something.
- Don't fade between shots. Cut, squeeze, or grow through the lens.
- Don't set the words in bold or capitals.
- Don't copy the example's plane, words or name. Copy the look.

## Style values

```yaml
style: Jelly Lens
format: 16:9, 30 fps
colour:
  background: "#000000"
  words: "#FFFFFF"
  card-top-glow: "#0B1B4D"
  card-bottom-edge: "#1FB2FF"
  blue-word: "linear-gradient(96deg, #7DB2FF, #3F6BFF 55%, #5B8CFF)"
  mist: "#12809F"          # fills the card while it melts
type:                      # free, Google Fonts
  font: Figtree
  big-line: { weight: 500, size: 138px at 1080p, tracking: -0.028em }
  request: { weight: 400, size: 61px at 1080p }
  close-up-typing: { weight: 400, size: 115px at 1080p }
card:
  size: 1014x513 at 1080p, corner 84px
  inside: near black, navy glow at the top, bright blue at the bottom edge
lens:
  size: about 3/4 of the frame width, sides curve in slightly, corners flare out
  edge: picture stretched outward and folded back on itself, thin white highlights
  colour: none, clear glass
  behind: pure black
moves:
  word: { start: 1.3x, settle: 0.3s, gap: 0.12-0.17s }
  blue-word: wipe left to right, 0.5s
  card-lands: { from: 1.5x, time: 0.4s, ease: out }
  typing: 18-26 letters a second
  melt: { fray: 1s, text-blurs-out: 0.3s, picture-sharpens: 0.7s, patch-travels: 2s }
  lens-fills-screen: 0.3s
  squeeze-to-lens: 0.15-0.25s
  glass-bar: one swing across, back, and out, 2.3s
  wall: { drift: a tenth of the frame height a second, pick: 0.4s }
pacing: { flashes: 0.13-0.16s, words: 1.5-2s, card-to-lens: 5-6s, total: 30-60s }
sound:
  music: { bright dance track, about 120 bpm }
  sfx: none in our example
  master: { loudness: -14 LUFS, true-peak: -1.5dB or lower }
voice: none
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/jelly-lens/) again and compare: every move in your video matches its clip there.
- Every result shown is a real one from my product, or clearly made up with my OK.
- The black is pure black behind every word, card and held lens. The one exception is a new picture growing over the old one.
- The glass has no colour of its own, and the main part of the subject stays clear of the bent edge.
- The subject stays in the same place when the material or season changes.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
