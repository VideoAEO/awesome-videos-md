# Dusk Census video style

Survey data told with tiny pixel people. Each person gets a dark purple room, the rooms fill with amber as a number grows, and then the rooms themselves fly into a chart. Slow camera, few cuts, voice led.

## At a glance

| | |
|---|---|
| **Good for** | Reports and surveys about people: customers, staff, patients or students. YouTube videos from 3 to 8 minutes, or a 60 second cut for LinkedIn. |
| **Not good for** | App demos, fast promos and topics with no data about people. |
| **Best audience** | Business viewers and curious people who like a story in the numbers. |
| **Pros** | Viewers remember the people, not only the percentages. Drawn in code, so there are no image credits to buy and new data is easy to swap in. |
| **Cons** | Needs real data with a clear split between groups, and a calm voice to lead it. |

You are building a finished YouTube video in this style. Work through "Start here" first, then follow the rest of this file.

## Start here

**Before anything else, get the references.** This file describes the style in words, and words are not enough to copy a look. The style's folder also holds reference images, a finished example video and working code. If the folder is not already on this machine, get it. Download only this style's folder, not the whole repo:

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
cd awesome-videos-md
git sparse-checkout set styles/dusk-census
```

Then open and look at every image in `styles/dusk-census/examples/keyframes/` and pull a few frames from `styles/dusk-census/examples/preview.mp4`, as "Reference images" below describes. If you cannot download the folder, say so plainly before going on, because the result will be less close to the style.

**Then study the style's live page: https://videoaeo.com/awesome-videos-md/dusk-census/** Open it in a browser and go through the whole page: the example video, every move clip and its caption, the shot types and their notes, the fonts, the sound, and the do's and don'ts. It shows how each move animates, which this file can only describe. Go back to it when you make the storyboard, before you build each move, and when you check your frames. Where the page and this file differ, follow the page. If you cannot open web pages, say so plainly before going on, then work from this folder.

Every video goes through six stages, in this order. Do not skip one or merge two.

1. **Ask what video I want.** In one message, ask me: what the video is about (I can drop in a URL, paste text, or just describe it), the length, and where the video will be used, because that sets its size (YouTube or a website: 1920x1080 (16:9); Shorts, Reels or TikTok: 1080x1920 (9:16); LinkedIn or Instagram feed: 1080x1350 (4:5). If I name somewhere else, ask me for the size), and what type of video it is (promo, product demo, explainer, thought leadership, social short or testimonial; this style's types are under "Video type and assets"). If this style has a presenter, ask how much of the video should show the face (about 10%, about 20% recommended, about 30%, or all of it), saying each choice's rough HeyGen cost; and if it is screen-share heavy, tell me it performs best with my screen recordings or screenshots. If I gave no link, also ask for my brand name, one accent colour and a logo if I have one. If I gave a link, do not ask for those: open the link, read that site's brand (name, main colours as hex codes, fonts, logo), show me what you found and ask "Should the video use this brand?". If I say no, or the link is not my own site, ask me for the brand details instead. Do not write the script until the brand is settled. If "Video type and assets" says this style does not make my type, tell me and suggest a style from `styles/index.md` that does. If it lists required assets for my type, ask me for them, saying how many of each and what size, and check what I send against that list. If anything is short (too few, too small, the wrong kind, no logo), tell me exactly what is missing and for which part of the video, ask for it, and wait. Do not write the script until the required assets are in. Whether screenshots are needed depends on my type: promo, product demo and testimonial always need the real assets; for an explainer (including a tutorial), thought leadership or social short in a style that shows screens, ask whether I want to show my own product or just the general vibe of the style, and follow the "General vibe" line under "Video type and assets". Then check which tools under "Recommended tools" are connected. If a tool marked Required is not connected, stop here and tell me how to connect it. For any other missing paid tool, tell me which free fallback you will use and what the video loses without it, and carry on. If a shot needs a job "Recommended tools" does not cover, pick the tool from `tools.md` at the top of the repo: always the one that gives the highest-quality result.
2. **Write the script.** Write what the voice says, from my content and my numbers, and beside each line write what the rooms, people or chart do. Show it to me as text. Make no pictures yet and spend no credits.
3. **Wait for my yes on the script.** Ask what to change. Do not start the storyboard until I approve the script.
4. **Make the storyboard.** Split the approved script into shots and check that every shot that needs one of my assets has one. If any shot is short, tell me which shot and what it needs, and wait for it. Then tell me what the full video will cost in credits, then make the storyboard as "Build steps" describes.
5. **Wait for my yes on the storyboard.** Show me the sheet and ask what to change. Do not build until I approve it.
6. **Build the final video.** Before building, check my assets against the approved storyboard once more, and if anything is short, tell me what and for which shot, and wait. Then build it, with the voice, the rooms and charts timed to it, and quiet music only if I want it (no sound effects), as "Build steps" describes. Check it, hand me one MP4, and tell me what it cost.


## Recommended tools

| Job | Best result | If you don't have it (free) |
|-----|-------------|-----------------------------|
| The agent | **Claude** (Claude Code) | Required |
| People, rooms and charts | HTML canvas filmed in Chrome, starting from `kit/dc.js` | Required, free |
| Voice | **ElevenLabs**, voice "Bill - Warm, Trusted, Authoritative" (voice ID `qPESHlSSuE2QWQXMt6DT`), with word timings | Record the script yourself |
| Assembly | ffmpeg, and the fonts Schibsted Grotesk, Inter and Pixelify Sans | Free |

No image or video model is needed. Setup is in `tools.md`.

## Video type and assets

**Types:** explainer, thought leadership.

| Type | Required assets | Optional assets |
|------|-----------------|-----------------|
| Explainer | Survey results or a table with one row per person, the one number to show, a group to compare, and where the data comes from | A second number for the line chart or the rings, a logo |
| Thought leadership | The same, plus the one point you want people to remember | The same |

**General vibe:** the rooms and charts must use my real numbers, with the source on screen. If I only want to see the look, use made-up ones and say so on screen.

**How much face:** none. There is no presenter in this style.

**Does not make:** product demo, promo, testimonial, social short. Suggest a style from `styles/index.md` that does.

## Reference images

The folder holds our own example, for a made-up booking app called "Larkfield" and its first 66 customers. Every name and number is invented.

| File | What it is | How to use it |
|---|---|---|
| `examples/preview.mp4` | Our own example (64 s, 16:9, silent) | Watch it first, start to end. Pull a frame every half second |
| `examples/keyframes/` | Seven frames from it, one per shot type | Check every frame you make against them |
| `kit/` | The code for every move | Start from this code. Change the people, numbers and words; keep the colours, timing and rooms |

The video in `examples/preview.mp4` is the source of truth for the look. Copy the look, not the content: use my people, my numbers and my words, not Larkfield, Nadia or its bookings.

## Look

- **Background.** One dark purple, from start to end.
- **Rooms.** One room is one person. A room with no amber must look empty before anyone reads a word.
- **People.** 56 x 48 pixels, about 45% of the room's height, with a darker one pixel outline. The person the room belongs to is near black, and other people glow purple.
- **Colour jobs.** Amber is always the number going up. In the charts, each group takes one colour and keeps it.

- **Dusk** `#231C2A`: The background, always.
- **Room top** `#2A212F`: Top of every room, behind the words.
- **Room floor** `#46364F`: Bottom of an empty room.
- **Amber** `#EAA871`: The number that grows, and the best group.
- **Glow purple** `#A64FD0`: Other people in the room.
- **Lilac** `#D584F6`: Names, callouts, the group to worry about.
- **Rose** `#E0608F`: The group in the middle.
- **Near black** `#1C1928`: The person each room belongs to.
- **White** `#FFFFFF`: Titles, room names, one drawn circle.

### On-screen type (set in code)

- **Room name:** Schibsted Grotesk SemiBold, About a tenth of the room’s height. White, centred at the top of the room.
- **What they are doing:** Schibsted Grotesk Regular, A touch smaller than the name. Pale lilac grey, two lines at most.
- **Chart title:** Inter Bold, 60 px at 1080p. White, top left.
- **Callouts and chart labels:** Inter SemiBold, 28 to 54 px. In the colour of the thing they name.
- **Big number:** Inter Bold, 150 px. With a small grey line under it.
- **Counter:** Pixelify Sans, 34 px. Lilac, in a thin purple box, top right.

## Shot types

1. **One room.** One person, alone in the frame, with a few plain facts underneath.
2. **The wall.** Every person in the survey, all at once. Rooms are too small to read, and that is fine.
3. **The key.** Three big rooms with a number under each, so viewers learn what the amber means.
4. **Rooms as a chart.** The same rooms, stacked by group. Dark ones sit on top.
5. **The line chart.** Thin grey lines, thick coloured ones, and the people walking on them.
6. **Rings of dots.** One dot is one person. Each ring is a smaller, closer group.
7. **The staircase.** A one-to-ten question drawn as steps, purple at the bottom and amber at the top.

## Motion and pacing

The camera glides, the people barely move, and only one thing changes at a time.

- **One person, then everyone.** Push in very slowly on one room. Bring in the facts one at a time, 0.75 to 2 seconds apart. Pull back in 2.5 s to the full wall, with the other rooms fading in during the first half second.
- **Rooms fill up with the number.** Explain the amber first with three big rooms: none, some and lots. Dissolve to the wall in half a second. Tick the counter while each floor rises at its own speed. Some never rise.
- **Dim everyone but the few.** Fade the other rooms to about a fifth in 1.3 s, glide towards the rooms that are left for 2.5 to 3 s, then add one short line with the count.
- **The rooms fly into a chart.** Fade the small words, then send all the rooms across at once. They settle in just over 2 s, in columns by group, with the dark rooms on top. Then the group names, then the counts.
- **People walk the lines.** Title, then grid, then lines drawn left to right in 1.5 to 3.6 s with people walking on the tips. Draw a thin white loop round the point that matters in 0.8 s.
- **Rings of dots.** One dot is one person. Start close on the smallest group and pull back, or start wide and push in. Each ring draws and its dots pop in over 0.8 s. End on two big numbers.
- **Pacing:** few hard cuts. Use a camera move or a dissolve, and keep coming back to the rooms between charts.

## Sound

- **Voice:** calm, and leads everything. Leave a second or two of quiet after the hardest fact.
- **Music (optional):** soft, 18 dB or more quieter than the voice.
- **Sound effects:** none needed.
- **Mix:** about -14 LUFS, true peak -1 dB or lower.

## Build steps

**For the script (stage 2):**

1. **Script.** Read my data first and find the one split between groups that matters. Then two columns: what the voice says, and what the rooms, people or chart do. Start with one named person, go to everyone, show the split, and come back to the first person at the end. Every spoken number must match the screen. Show it to me and wait for my yes.

**For the storyboard (stage 4, after my yes on the script):**

2. **Shots.** Give every part one of the seven shot types.
3. **Cost check.** The picture spends no credits. Tell me the cost of the voice, if I use one.
4. **Stills.** One finished still per shot, made with the kit and my real numbers.
5. **Sheet.** Number the stills, put three frames from `examples/keyframes/` beside them, show it to me and wait for my yes.

**For the final video (stage 6, after my yes on the storyboard):**

6. **Voice.** Record or make it. Get the time of every spoken word.
7. **People.** Put mine into `kit/dc.js`: `NAMES`, `SOLO` and `TEAM` for the words in the rooms, the group sizes and `need` (how many stay dark in each group) in `INIT0`, and `TOPH` for how full the rooms get.
8. **Charts.** Change the numbers in `sort`, `line`, `rings` and `stairs`. They are typed in each scene, so check them against the rooms.
9. **Times.** Set scene lengths in `LEN` so each move lands on its words.
10. **Render** with `kit/cap.py`, then join with `kit/as.sh` and add the voice.
11. **Check** a frame every half second: no word over another, no number that disagrees with the voice, no text that shakes.
12. **Deliver.** One MP4 at the size I chose, H.264, AAC audio. Tell me what it cost.

## Do's and don'ts

- Do start with one person and give them a name.
- Do show what the amber means on big rooms before the wall fills up.
- Do keep one meaning per colour from start to end.
- Do use the same rooms for the chart, so viewers see where it came from.
- Do come back to the first person at the end.
- Do say where the data comes from.
- Don't ask viewers to read the small rooms.
- Don't fill the wall with people who all look the same.
- Don't make a big camera move while the amber is rising.
- Don't use another orange or yellow for something else. Amber must stay special.
- Don't show more than three lines on a chart.
- Don't use made-up numbers in a real video.
- Don't copy the example's words, numbers or names. Copy the look.

## Style values

```yaml
style: Dusk Census
format: 16:9, 1920 x 1080, 24 fps
colour:
  background: "#231C2A"
  room: { top: "#2A212F", floor: "#46364F" }   # flat for the top third, then a gradient
  amber: "#EAA871"          # the number; browner towards the top of the room
  other-people: "#A64FD0"   # with a soft glow
  lilac: "#D584F6"          # names, callouts, the group to worry about
  rose: "#E0608F"
  the-person: "#1C1928", outline "#07060B"
type:                        # all free, Google Fonts
  room-name: Schibsted Grotesk 600
  room-activity: Schibsted Grotesk 400, "#DDD5E1"
  titles-and-charts: Inter 700 / 400
  counter: Pixelify Sans 500
people:
  size: 56 x 48 pixel grid, about 45% of the room's height
  outline: 1 pixel, darker than the body
  movement: 2 drawings, 3 changes a second   # walking: 4 drawings, 7 to 9 a second
wall:
  rooms: 11 x 6
  room-shape: 158 x 134, gap 10 sideways, 36 down
motion:
  camera: slow start, slow stop
  pull-back: 2.5s
  dim-the-rest: 1.3s, to 20%
  rooms-fly: 1.75s each, spread over 0.55s
  text-in: 0.45s fade out of a 9px blur
  circle: 0.8s
  between-scenes: 0.25s fade to the background
sound: voice led, quiet music 18 dB below
```

## Checks

Before you call the video done:

- Open the style's page (https://videoaeo.com/awesome-videos-md/dusk-census/) again and compare: every move in your video matches its clip there.
- The number of dark rooms is the same on the wall, in the chart and in the voice.
- Every number said matches the screen, and the source is on screen.
- Amber means one thing, start to end.
- Three frames from your video look like the same series as `examples/keyframes/`.
- Every word is spelled right.
- The final file plays from start to end with sound.
