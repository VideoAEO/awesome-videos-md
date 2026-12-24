# Trinket Sky video style

Short black words drop onto a pale blue sky and slide apart to let tiny 3D objects in between them. The camera pulls back to show a whole field of those objects, gets very close to a chat, and watches a friendly helper do a job and ask before it spends money. A wheel of jobs turns on the beat, and round tokens flip into ticks.

## At a glance

| | |
|---|---|
| **Good for** | Launches of apps, assistants and services that do small jobs for people, 35 to 80 seconds. |
| **Not good for** | Detailed tutorials, or a serious subject. |
| **Best audience** | People buying for themselves or a small team: consumer apps, home services, simple business tools. |
| **Pros** | Warm and easy to follow. No image or video model needed, and the objects can be reused in every video. |
| **Cons** | The 3D objects take time to make: about 15 minutes to render on an ordinary computer, plus fixes. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/trinket-sky
```

Then open and look at every image in `styles/trinket-sky/reference/` and pull a few frames from `styles/trinket-sky/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/trinket-sky/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write the script from my content (for this style: the on-screen words, the objects and the list of jobs, plus a voice-over only if I asked for one) and show it to me as text. Make no images yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with on-screen words, objects and music (voice only if I asked for one), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code, on **Claude Opus 5.6**) | Required |
| Objects and helper | **Blender** through Python (`pip install bpy`), starting from `kit/obj.py` | Required, free |
| Every frame | A web page filmed in **Chrome** with Playwright, starting from `kit/ts.js` | Required, free |
| Music | `sounds/music.ogg`. Included, free to use | Already included |
| Voice (optional: the style works with music only) | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`) | No voice, or record the script yourself |
| Assembly | ffmpeg | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** promo, product demo, social short.

| Type | Required assets (how many, what size) | Optional assets |
|------|---------------------------------------|-----------------|
| Promo | Product name and logo, three to five jobs it does | A mascot (front and side picture), a list of objects you want |
| Product demo | The same, plus one to three screenshots, 1600 px wide or more | A short screen recording |
| Social short | Product name and one job it does | A mascot |

**General vibe (no screenshots):** draw one simple card and one chat for the product, with no invented numbers or customers.

**Does not make:** explainer, thought leadership, testimonial. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example made in this style, for a made-up moving-house helper called "Fennimo". Nothing from the video the style was drawn from is kept here.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (37 s, 16:9, with the style's music) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Six frames from it, one per shot type | Check every frame you make against them |
| `reference/frames/` | Six moments halfway through a move | The target for how far each move has got mid-shot |
| `kit/` | The code for every scene and object | Start from this code. Swap the words, jobs and objects; keep the timing and the light |

The video in `examples/preview.mp4` is the source of truth for the look. Where a key frame and the video differ, go by the video.

Copy the look, not the content: use my product, jobs and words, and design a new helper. Don't reuse the blue bird or the name.

## Look

- **Frame.** 16:9, 1920x1080, 30 frames a second. For 9:16, use one or two words a line, stack the helper above the card, and use fewer objects across the field.
- **Stage.** Almost white `#FBFDFF`. On word scenes a soft blue glow `#B7D8FF` rises from the bottom right and drifts slowly. While a job runs, the glow is swapped for a soft grey shade on the right.
- **Objects.** Simple 3D things people know at a glance. All of them share one soft light from the top left, clean shapes and slightly glossy or felt surfaces. A soft floor shadow only when one object stands alone, like the van or the helper on its box. A few strong colours: cobalt, tomato, butter, mint, kraft, wood.
- **Helper.** A small, soft, simple character in a round frame with a warm background, its name in a white pill below. The pill grows to show what it is doing.
- **Cards and bubbles.** White cards with 48 px corners and wide, soft blue-grey shadows. The person's bubble is pale blue, the helper's pale grey.
- **Blue.** `#2458E6` for buttons, ticks and the rolling line only.

### On-screen type (set in code)

- **Big words:** Wix Madefor Display SemiBold, 118 to 150 px, near-black. The question, the counter and the sign-off line are 56 to 74 px.
- **Rolling line:** the same font at 92 px, in blue.
- **App text:** Wix Madefor Text Medium and SemiBold, 23 to 36 px, filmed closer for chats. Card titles use the Display font at 44 to 50 px.

## Motion and pacing

- **Words:** each rises about half its height in 0.45 seconds and settles softly. The next starts 0.1 to 0.18 seconds later, and the line stays centred as it grows. When an object joins, the words part first (0.36 seconds) and the object pops in just after, a little too big, then settles. Words leave in reading order, about 0.08 seconds apart.
- **Field:** the camera pulls back in about 0.9 seconds and holds for a second or so. Objects rock slowly, out of step. Then they all spiral to the middle in half a second.
- **Chat:** push in to the typing dots in 0.9 seconds, up to 2.75 times closer. Type about 17 letters a second and slide the camera along with the text.
- **Card:** one row lifts off the list (0.3 seconds), grows into a full card (0.6 seconds), then the camera pushes in to the button (0.7 seconds). Wait a moment before the press.
- **Done:** the van drives in (0.7 seconds), stops with a small dip, a blue tick badge pops on, then it drives off as the words leave.
- **Wheel:** a new job every second, each turn 0.4 seconds with a small overshoot. The name above never moves.
- **Tokens:** eight of them ride round the counter. The front ones are over twice as big as the back ones. Each flips in 0.3 seconds and comes back as a tick.
- **Pacing:** 35 to 80 seconds. Tell one to three small stories, with a rest of short lines between them. Change scenes on the beat.

## Sound

Music only in our example. No sound effects.

- **Music:** bright and light, 120 beats a minute. Use `sounds/music.ogg` unless I ask for a new one. One beat is 0.5 seconds, and every scene starts on a beat.
- **Voice (optional):** ask me at stage 1 whether I want one. If yes: one take, ElevenLabs public library voice **"Bill - Warm, Trusted, Authoritative"**, voice ID `qPESHlSSuE2QWQXMt6DT`, default settings, normal speed, with the music about 14 dB quieter than it.
- **Mix:** about -15 LUFS, true peak below -1.5 dB.

## Build steps

**For the script (stage 2):**

1. **Words, jobs and objects.** There is usually no voice, so the script is a list: the opening lines and their objects, the question, the chat, the one job shown in full, the wheel of jobs and the sign-off. Show it to me as text and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Model the objects** by adding a short function per object to `kit/obj.py`. Render one small test of each (256 px) and look at them side by side: same light, same colours, easy to name.
3. **Cost check.** This style spends no image or video credits. Say so, plus the voice cost if there is one.
4. **Stills.** Draw one or two frames per scene with `python3 cap.py out 1.5,7,12`.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Render** the objects at full size, 24 frames for the ones that rock, then run `post.py`.
7. **Time it.** Scene starts are in `S` at the top of `ts.js`. Keep them on the beat.
8. **Draw** every frame with `python3 cap.py frames`, then join them to the music with `finish.sh`.
9. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do pick objects people know at a glance: a key, a kettle, a box.
- Do light every object the same way, so they look like one set.
- Do let the words move apart before the object lands.
- Do get very close to the chat. One bubble at a time.
- Do show the helper asking first before it spends money.
- Do use the refrain (the wheel of job lines) as a rest between busy scenes.
- Don't put more than three small objects in one sentence.
- Don't use emoji in place of the 3D objects.
- Don't use a second accent colour for buttons or ticks.
- Don't show a real company's logo without permission.
- Don't make the helper too lifelike. Simple and soft reads as friendly.
- Don't fill the screen with app windows. Show one card.
- Don't copy the example's bird, words or name. Copy the look.

## Style values

```yaml
style: Trinket Sky
format: 16:9, 1920x1080, 30 fps
colour:
  stage: "#FBFDFF"
  sky-glow: "#B7D8FF"        # soft, bottom right, drifts slowly
  work-shade: "#D5DBE5"      # right side, while a job runs
  ink: "#0B0E14"
  action: "#2458E6"
  bubbles: { person: "#CFE4FF", helper: "#E6E9EE" }
type:
  words: { font: Wix Madefor Display, weight: 600, size: 118-150px }
  small-lines: { font: Wix Madefor Display, weight: 600, size: 56-74px }
  app: { font: Wix Madefor Text, weight: 500-600, size: 23-36px }   # card titles: Display, 44-50px
objects:
  look: simple 3D, soft studio light, clear shapes, floor shadow only when one object stands alone
  size: 1.1x the letter size in a line, 112px in the field
  motion: slow rock, 2-3s a cycle
words: { rise: 0.45s ease-out, stagger: 0.1-0.18s, gap: 0.36s, object pop: 0.42s with overshoot }
field: { pull-back: 0.9s, hold: 1-1.3s, rush-in: 0.5s spiral }
chat: { push: 2.75x in 0.9s, typing: 17 letters a second, camera: follows the text }
card: { lift: 0.3s, grow: 0.6s, push to button: 0.7s, press: 0.1s }
done: { drive in: 0.7s, badge: 0.35s with overshoot }
celebration: { helper hops once a beat, confetti falls behind and in front }
wheel: { every: 1s, turn: 0.4s with a small overshoot }
tokens: { count: 8, front-to-back size: 2.3x, flip: 0.3s }
pacing: { story: 5-19s, refrain line: 1s, total: 35-80s }
sound:
  music: bright, light, 120 bpm
  sfx: none in our example; soft taps on the words are optional
  master: { loudness: -15 LUFS, true-peak: below -1.5dB }
voice: none
```
