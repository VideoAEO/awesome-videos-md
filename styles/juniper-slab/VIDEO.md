# Juniper Slab video style

A vertical short where thick dark green slabs do the explaining. They land on pale paper, open into notes, get packed into a case and pass words along dotted lines, while a coral cut-paper character reacts. A speaker drops in up to three times. Voice led, no music needed.

## At a glance

| | |
|---|---|
| **Good for** | Shorts, Reels and LinkedIn videos of 30 to 60 seconds that explain a method with three to six named parts. |
| **Not good for** | Charts, app demos and customer stories. |
| **Best audience** | Small business owners and busy teams who scroll on a phone. |
| **Pros** | Each part gets a named slab, so people remember it. Every picture is made in code, so there are no image credits to buy. |
| **Cons** | Needs a script with short, clear names for each part. |

You are building a finished vertical short in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/juniper-slab
```

Then open and look at every image in `styles/juniper-slab/examples/keyframes/` and pull a few frames from `styles/juniper-slab/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/juniper-slab/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the presenter says, from my content, and beside each line write which slab is on screen, what it does and what the character does. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the presenter's voice, the slabs, character and words timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Slabs, character and words | HTML canvas and a small WebGL lens, filmed in Chrome, starting from `kit/js.js` | Required, free |
| The speaker | Your own camera footage, or **HeyGen** (your digital twin or a stock presenter) | Film yourself on a phone. Or leave the speaker out and let the slabs carry it |
| Voice | The voice in the speaker footage. For an AI avatar, **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Vollkorn and Instrument Sans | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Social short | The method or idea, with three to six named parts, and one real example of it in use | Footage of a person talking (1080x1920 or larger, or an AI avatar), a logo, brand colours |

**General vibe:** warm and a little funny. Pick a character that fits my topic, cut from coral paper: one flat shape, thick edges, two eyes. The octopus belongs to our example.

**How much face:** recommend about 15% for this style, in short visits of 2 to 3 seconds.

**Does not make:** product demo, promo, testimonial, data explainer. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up holiday cover app called "Wrenkeep". The speaker is a HeyGen digital twin.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (34 s, 9:16, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the words, objects, character and footage; keep the type, timing and layouts |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my words, my objects and my own character, not Wrenkeep, its octopus or its notes.

## Look

- **Frame.** Made for 9:16 at 25 frames a second. For 16:9, put the speaker on one side and the slabs on the other, and lay dotted paths left to right.
- **Light.** One lamp at the top left. Every shadow falls down and to the right, soft and long. Slabs have a visible side and a pale line on the top left edge.
- **Lens.** Everything drawn goes through the lens in `kit/js.js`: slightly bowed edges, a slow tilt, soft top and bottom. The speaker never does.
- **Speaker.** Full frame, or below the page from 44% down. Exactly as filmed: no colour change, no dark corners.
- **Bottom fifth.** Keep it clear of words. Apps put their buttons there.
- **Colour jobs never change.** Labels and notes are green. Coral is the character and the moment something happens. Mint is the key word.

- **Paper** `#E1DBD6`: the page, lighter in the middle.
- **Paper edge** `#CBC6C1`: the corners of the page.
- **Slab green** `#315D49`: where the light hits a slab.
- **Slab shade** `#1A342A`: the rest of the slab.
- **Black green** `#04100B`: open notes, discs, small labels.
- **Coral** `#EE6F49`: the character, ticks, the flash on a slab.
- **Mint** `#86E0C2`: the key word on green. On paper, use the darker #4F9F86.
- **Ink** `#12241D`: words and dotted lines on paper.

### On-screen type (set in code)

- **Opening words:** Vollkorn Bold and Bold Italic, 108 to 150 px. One word or two at a time, each a step across from the last.
- **Slab label:** Vollkorn SemiBold Italic, 58 to 66 px. Two to five words beside a solid white icon.
- **Note line:** Vollkorn Medium, 60 px. Short lines that type on.
- **Last line of a note:** Vollkorn SemiBold Italic, 92 px. The point, in mint.
- **Words over the speaker:** Vollkorn Bold, 96 to 150 px. White, with the last word in dark green.
- **Small print:** Instrument Sans, 32 to 38 px. The name on the bar and the line under the logo.

## Shot types

1. **The character.** The coral octopus fills the lower half of an empty page. The question stacks up above it.
2. **Slabs over the speaker.** Paper and slabs on top, the speaker below. The slabs lean a little, left then right.
3. **The open note.** One tall, near-black note with its green label across the top edge.
4. **The ask bar.** A wide green bar, a dotted line up to the slab it asks, and words on the line.
5. **The packed case.** One solid green object with pale tags slotted into it.
6. **The decision card.** A tall green card with a white question and two dotted paths.

## Motion and pacing

Nothing fades in. Things pop, grow, land, unroll or type on. Fast moves leave a real motion blur, still ones stay sharp.

- **The character grabs its jobs.** Words: A new word lands every 0.3 s, each one a step to the side. Pull back: The view pulls back in 0.75 s, while the character shrinks to the middle. Arms: Six arms reach out one after another, 0.2 s apart. Each takes 0.5 s. React: Eyes follow each arm, then the brows tilt. The blink takes about 0.2 s.
- **Slabs land over the speaker.** Split: The page takes the top 44% of the frame and the speaker keeps the rest. Land: Each slab swings in from the side in 0.42 s and goes a touch too far before it settles. Nudge: Each new slab bumps the ones above it by a few pixels. Beat: One slab per spoken name. Leave 0.3 to 0.5 s between them.
- **A label opens into a note.** Widen: A small square stretches into a label in 0.4 s, and the words type on. Unroll: The note rolls down like a blind in 0.8 s. It can also grow from the middle. Tick: Each line types on, then gets a thick coral tick. Point: The last line is bigger, mint and italic.
- **Words run along the line.** Ask: The question types into the bar at about 30 letters a second. Line: A dotted line runs to the slab in 0.4 s, and the slab flashes coral. Travel: The answer slides along the dotted line, letter by letter, and bends round the corners. Reply: It comes out as a mint slab above the character.
- **Tags fly in and slot.** Fly: Six pale tags spin in from both sides, 0.2 s apart. Each flight takes 0.75 s. Slot: A tag turns level and slows down just before it seats. Close: The lid slides up in 0.5 s, a label lands and the character puts its shades on. Leave: The case leans back, then slides off to the right.
- **Follow the path.** Build: White question first, then the labels open from thin upright slits in 0.3 s each. Split: The path splits in two with a yes and a no. One path of up to four steps works too. Travel: A tiny copy of the character walks the dotted line, and each label it passes turns mint. Done: The unused side dims, and a coral tick lands on the last label.
- **Pacing:** a new scene about every 4 seconds, and something moves inside each scene. The speaker for about 15% of the video.

## Sound

- **Voice:** leads everything. Start each move on the word that needs it.
- **Music (optional):** 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Name the three to six parts first, two to five words each. Then two columns: what the speaker says, and which slab or object is on screen. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the six shot types.
3. **Cost check.** The drawn scenes spend no credits. Tell me the cost of the avatar and voice, if I use them.
4. **Stills.** One finished still per shot, made with the kit and my real words.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Speaker and voice.** Get the footage or make the avatar. Get the time of every spoken word.
7. **Words and objects.** Put mine into the scenes in `kit/js.js`. Redraw the character in `octo` and the icons in `icon`.
8. **Build** each move from `kit/js.js`, and land each slab on the word it names.
9. **Render** with `kit/cap.py`, join with ffmpeg and add the voice.
10. **Check** a frame every half second: nothing over the eyes or mouth, no clipped words, every shadow falling the same way.
11. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give each part of your story its own slab, with a name of two to five words.
- Do keep the light at the top left, so every shadow falls down and to the right.
- Do let the character react before the next thing happens.
- Do reuse the same slabs from scene to scene, so people learn them.
- Do blur the fast moves and keep the still ones sharp.
- Do keep the bottom fifth of the frame clear of words. Apps put their buttons there.
- Don't fill the page with green. The paper needs room.
- Don't add a second bright colour beside coral.
- Don't write a full sentence on a slab.
- Don't fade things in. Pop, grow or land them, or type them on.
- Don't put words over the speaker's eyes or mouth.
- Don't change the colours of the speaker footage. Use it as filmed.
- Don't copy the example's words, character or name. Copy the look.

## Style values

```yaml
style: Juniper Slab
format: 9:16, 1080 x 1920, 25 fps
colour:
  paper: { middle: "#EAE5E0", main: "#E1DBD6", edge: "#CBC6C1" }
  slab: { shade: "#1A342A", light: "#315D49", side: "#0C1E17" }
  note: { shade: "#000201", light: "#10291F" }
  mint: { on-green: "#86E0C2", on-paper: "#4F9F86" }
  coral: { light: "#F48158", main: "#EE6F49", side: "#8E3A24" }
  ink: "#12241D"
  grid: "rgba(90,82,78,.16)"   # every 62px, fades out at the ends
type:
  labels: Vollkorn SemiBold Italic    # free, Google Fonts
  sentences: Vollkorn Medium
  small-print: Instrument Sans        # free, Google Fonts
  label: 58-66px
  note-line: 60px
  opening-words: 108-150px
  over-speaker: 96-150px
slab:
  corner: 30-40px, 58px on the wide bar
  thickness: 13-27px, seen below and to the right
  light: one soft band across it, pale line on the top left edge
  shadow: three layers, down and right, the longest about 150px
  tilt: up to 2 degrees
lens: { bowed-edges: 4.5%, slow-tilt: a few degrees over a scene, soft: top and bottom eighth }
moves:
  slab-lands: { 0.42s, small overshoot }
  label-opens: 0.4s
  note-unrolls: 0.8s
  arm-reaches: { 0.5s, 0.2s apart }
  tag-flies: { 0.75s, 0.2s apart }
  typing: 30-46 letters a second
  dotted-line: { 0.4s, dash 10px, gap 7px, corner 40-70px }
  blur: 20 samples a frame on fast moves
speaker: { as filmed, top edge at 44% or full frame, hard cuts only }
pacing: { scene: about 4s, speaker: 14%, visits: 2-2.3s }
sound:
  voice: leads all the way
  music: optional, 18dB or more under the voice
  sfx: none needed
  master: { loudness: -14 LUFS, true-peak: -1dB }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/juniper-slab/) again and compare: every move in your video matches its clip there.
- Every slab name matches what the voice says.
- Every shadow falls down and to the right.
- No slab or word covers the eyes or mouth.
- Coral and mint keep the same job from start to end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
