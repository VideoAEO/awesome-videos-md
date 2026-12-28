# Bargain Aisle video style

A loud, thick-lined cartoon set in a shop. One deadpan character barely moves her face while everything round her shouts: crooked price tags, see-through sale banners, thoughts that ripple out in rings, and real-looking objects that drop out of nowhere. Every idea gets its own flat background colour.

## At a glance

| | |
|---|---|
| **Good for** | Explaining why people buy, choose, waste or overpay: pricing, habits, marketing tricks. Videos of 3 to 8 minutes. |
| **Not good for** | App demos, serious news and calm, elegant brands. |
| **Best audience** | Curious viewers who like a joke with their facts. |
| **Pros** | No camera, presenter or drawing skill needed. The character is drawn in code, so she looks the same in every scene, and the only paid tool you need is Claude. |
| **Cons** | It is loud, and the pace needs many small scenes, so a long video takes more building than a slide-style one. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/bargain-aisle
```

Then open and look at every image in `styles/bargain-aisle/reference/` and pull a few frames from `styles/bargain-aisle/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/bargain-aisle/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the narrator says, from my content, and beside each line write what the character does and what gets drawn. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the narrator's voice if I want one, the drawings timed to it, and music or sound effects only if I want them, as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| Character, scenes and words | HTML canvas filmed in Chrome, starting from `kit/` | Required, free |
| Real-looking objects | **Blender**, starting from `kit/props.py`, saved as see-through pictures | Cut-out photos of your own product, or draw them flat |
| Voice (optional) | **ElevenLabs**. Pick a voice that is dry and quick, with a sense of humour, with word timings | Record the script yourself, or tell the story without words |
| Music (optional) | A public-domain (CC0) track | Leave it out |
| Assembly | ffmpeg, and the fonts Archivo and Outfit (in `kit/`) | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Explainer | The topic, script or article | An idea for the character, a brand colour, a logo for the end card |

**General vibe:** use made-up examples. Never show made-up facts as if they were real ones about my product.

**How much face:** there is no presenter in this style, so skip that question in stage 1. Ask instead who the character should be, and suggest three.

**Does not make:** product demo, promo, thought leadership, testimonial, fast social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example: Mabel, a deadpan tortoise in a shop, finds out why there is a price nobody is meant to pick. Nothing from any other video is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (36 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/` | A note on what to look at | Read it once |
| `kit/` | The code for the character and every move | Start from this code |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: design my own character and tell my own story. Don't reuse the shop and the kettles.

## Look

- **Frame.** The size I chose in stage 1. Made for 16:9 at 24 frames a second. The character is drawn 12 times a second; cameras, tags and words move at 24.
- **Line.** Black outline, 5 to 7 px at 1080p, round ends, flat fills, no shading on the character.
- **Character.** Half-closed eyes, small mouth, one mood. Same colours in every scene, except one single tint when we are inside her head.
- **Shop.** Quiet boxes in teal and mint. One real-looking object per key scene, so the eye knows where to go.
- **Tags.** The live price is red on yellow, tilted 1 to 3 degrees. Other prices are grey.
- **Colours.** Shop cobalt `#527BE4`: shelf scenes. Cream `#FFF4DC`: shop floor scenes, grid paper, thought words. Tag yellow `#F6D20F`: the price that matters. Price red `#EF3009`: live prices, strike lines, loud words. Shelf teal `#1D6684`: quiet boxes and doodles. Mint `#86C9AC`: more quiet boxes. Pressure pink `#EE5F8E`: the sale banner scene. Pay-off pink `#F9B9C1`: the last scene. Grid blue `#CFE2EF`: the card that names an idea. Burst lime `#E6FE8C`: sunburst behind the named idea. Ink `#0E0C10`: character outline, falling shapes. Mabel tan `#DDA66C`: our character: skin. Mabel green `#2F7F68`: our character: shell.

### On-screen type (set in code)

- **Prices:** Archivo Italic Black, a little wide, about 85 to 100 px. Red on a yellow tag, old price struck out.
- **Thoughts:** Archivo Italic Black, widest, about 60 px. Cream with a dark outline, two short lines.
- **Shouted word:** Archivo Italic Black, widest, about 210 px. Cut into strips that sit slightly out of line.
- **Idea name:** Archivo Italic Black, narrow, about 290 px. Steel grey with an orange edge.
- **Sale banners:** Outfit Black, about 90 to 108 px. Capitals on a see-through strip.
- **Small labels:** Archivo Italic, semi-narrow, about 30 to 55 px. Quiet grey or brown.

## Shot types

1. **The shelf.** One flat colour, quiet boxes, and a single real-looking object with a loud price.
2. **The comparison.** The character holds both options on grid paper while thin green lines name the prices.
3. **Inside her head.** Wavy coloured rings, and the character tinted one colour with a big shouted word.
4. **The idea, named.** No character. A real-looking object lands on the name of the idea.
5. **The line-up.** Flat black shapes in a row, with only the winner fully in colour.
6. **The shop floor.** The character stands still, full height, while things happen to her.

## Motion and pacing

- **Drop down the shelves, stop on the shiny one.** Camera: slides past two shelves in about 2 s and slows as it lands. Tags: pop on one after another, about 0.3 s apart. Each one takes about 0.2 s and grows slightly too big first. Old price: gets struck out in 0.2 s, just after the new one lands. Character: her neck stretches into frame in about 0.3 s, then her eyes go wide.
- **Lines grow out of things.** Set-up: coloured squares pop onto tilted grid paper, 0.07 s apart. Camera: pushes in by about 25% over 1.4 s. Lines: thin green lines shoot out in 0.2 s. Cards: each price pops up on the end of its line. The second line starts 0.35 s after the first.
- **Inside her head.** Rings: soft wavy rings keep growing outwards and never stop. Tint: the character is redrawn in one violet, so you know this is not real life. Thoughts: six short thoughts pop in around her, about 0.4 s apart, and her eyes follow each one. Release: all the thoughts vanish at once and one cut-up word takes over.
- **Name the idea by dropping something on it.** Wait: the grey name sits alone for about 0.7 s. Drop: a real-looking object falls in from the top in 0.3 s. Hit: a sunburst fires, the name squashes, tips over a little and gets an orange edge. Explain: a one-line meaning pops in 0.75 s later.
- **Sale banners pile on.** Swing: each strip swings in from about 60 degrees in 0.17 s. Rhythm: one roughly every third of a second, six in total. See-through: you can still see the character through them. Reaction: each one makes her lean away and sink lower, until she shuts herself in her shell and peeks out.
- **Black shapes fill the trolley.** Shapes: flat black outlines only, so you read them in a blink. Rhythm: one lands every quarter of a second, and the trolley dips each time. The big one: a short gap, then one huge shape squashes everything. Character: she barely reacts, until the huge one lands. Then she ducks into her shell and comes back unimpressed.

## Sound

- **Voice (optional):** dry and quick, with a sense of humour. It leads, and the pictures follow its words.
- **Music (optional):** upbeat, about 140 beats a minute, about 15 dB under the voice. Stop it for a moment when the idea gets its name.
- **Sound effects (optional):** short and real (a till, a trolley, a paper tag), only on landings, tags and banners.
- **Mix:** about -14 LUFS with a voice, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Two columns: what the narrator says, and what the character does. Give each scene one idea the viewer can see. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Character.** Design my character with the kit's drawing code: front, side and four expressions. Use the same one in every scene.
3. **Shots.** Pick one of the six shot types for each beat.
4. **Stills.** Draw one finished still per shot with the kit.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** If I want one, make it or use my recording, and get the time of every spoken word.
7. **Draw.** Start each scene from the closest one in `kit/`. Time each action to its word.
8. **Render** each scene (see `kit/README.md`), then join them with ffmpeg and add the sound.
9. **Check** a frame every half second: no clipped limbs, nothing crossing the words, the character the same in every scene.
10. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do give the character one mood and let the shop do the shouting.
- Do use one flat background colour per idea.
- Do pop tags, thoughts and banners on one at a time, on the word.
- Do put one real-looking object among the flat drawings in key scenes, so the eye knows where to go.
- Do name the main idea on its own card, and drop something funny on it.
- Do let the words hold still once they land.
- Don't let text, tags or banners shake or drift.
- Don't colour every product. Keep the losers grey, black or teal.
- Don't keep the character pulling big faces. Her normal face is bored, and a shock lasts a second at most.
- Don't use straight, tidy tags. A small tilt is what makes them feel cheap and loud.
- Don't put more than one loud price on a shelf.
- Don't copy the example's story, character or words. Copy the look.

## Style values

```yaml
style: Bargain Aisle
format: 16:9, 24 frames a second
character:
  drawn: 12 poses a second, black outline 5-7px at 1080p
  mood: deadpan, half-closed eyes, small mouth
  same colours in every scene, one tint only inside her head
background: one flat colour per idea
  shelf: "#527BE4"
  paper: "#FFF4DC"
  pressure: "#EE5F8E"
  line-up: "#BDE2D2" wall, "#2A7C93" counter
  idea name: "#CFE2EF"
  pay-off: "#F9B9C1"
type:
  main: Archivo Italic 900, width 75 (names) to 125 (thoughts)
  banners: Outfit 900
tags:
  live price: red "#EF3009" on yellow "#F6D20F", tilt 1-3 degrees
  quiet price: grey on pale grey
motion:
  tag-pop: { length: 0.2s, overshoot: small, gap: 0.25-0.35s }
  shelf-camera: { length: 2s, slows into the stop }
  push-in: { amount: 25%, length: 1.4s }
  callout-line: 0.2s, then its card pops
  thoughts: { gap: 0.4s, count: 6 }
  drop: { fall: 0.3s, squash on landing }
  banner: { swing: from 60 degrees, length: 0.17s, gap: 0.33s, see-through: 12-18%, neighbours may overlap }
text: holds still after it lands
pacing: { average cut: ~3s, half of the shots under 2s, stillness after a joke: 0.5s }
sound: { voice first, music 15 dB under, a short real effect on the biggest moments, final mix about -14 LUFS }
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/bargain-aisle/) again and compare: every move in your video matches its clip there.
- One loud price per shelf, and every other price is grey.
- The character looks bored, except for shocks of a second or less.
- Tags are tilted, and nothing shakes after it lands.
- Each idea has its own flat background colour.
- Every word is spelled right.
- Every fact about my product came from me.
- The final file plays from start to end.
