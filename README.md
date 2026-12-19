<div align="center">

<a href="https://videoaeo.com/awesome-videos-md/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.png">
    <img src="assets/logo-light.png" width="347" alt="awesome-videos.md">
  </picture>
</a>

# Awesome VIDEO.md

**Copy a prompt. Get a video in that style.**

A collection of `VIDEO.md` files. Each one is a prompt that tells an AI coding agent how to build a whole video in one editing style.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
![Styles](https://img.shields.io/badge/styles-45-0b5cff)
![License](https://img.shields.io/badge/license-MIT-2f2a28)

[Browse the styles](https://videoaeo.com/awesome-videos-md/) · [Add a style](CONTRIBUTING.md) · [Request a style](../../issues/new/choose)

</div>

> **Status:** early. 45 styles are in, more are on the way.

## Watch an example

This video was made with the [Glass 3D](styles/glass-3d/) prompt: the pictures, the on-screen words, the sound effects and the music.

<div align="center">
  <a href="styles/glass-3d/examples/preview.mp4"><img src="styles/glass-3d/examples/preview.gif" width="720" alt="Watch the Glass 3D example video"></a>
  <br>
  <a href="styles/glass-3d/examples/preview.mp4"><b>▶ Watch the full video with sound (82 seconds)</b></a>
</div>

## How to use

Paste one line into Claude Code (or Codex, or Cursor):

```
Make a Glass 3D video with https://github.com/VideoAEO/awesome-videos-md
```

That is the whole prompt. The agent downloads that style's folder from this repo and follows it. Swap "Glass 3D" for any style in the [collection](#collection).

Then every style runs the same way:

1. **It asks what video you want** and where it will be used, which sets the size (YouTube 16:9, Shorts, Reels and TikTok 9:16, LinkedIn or Instagram feed 4:5). Drop in a link, paste text, or just describe it. If you give a link, it reads that site's brand (colours, fonts, logo) and asks whether the video should use it.
2. **It writes the script.** You approve it, or ask for changes.
3. **It makes a storyboard** and tells you what the video will cost. You approve it, or ask for changes.
4. **It builds the final video,** with voice, on-screen words, sound effects and music.

Each style's `tools.md` lists what to connect first. Sound effects and music come with the style.

## Tools

[`tools.md`](tools.md) is the guide every style picks its tools from: for each job (3D, pictures, motion, words on screen, voice, presenter, sound, assembly), which tool gives the highest-quality result, its pros and cons, its cost, and exactly when to choose it. For example: OpenArt for illustrated or realistic 3D, Blender for model-based 3D that must stay identical from shot to shot, code for every word on screen.

## For AI agents

If someone asked you to make a video with this repo, do this and nothing else:

1. Find the style they named in [`styles/index.md`](styles/index.md). If they named none, show them the list and ask.
2. Download only that style's folder:

   ```
   git clone --depth 1 --filter=blob:none --sparse https://github.com/VideoAEO/awesome-videos-md
   cd awesome-videos-md
   git sparse-checkout set styles/<style-folder>
   ```

3. Open `styles/<style-folder>/VIDEO.md` and follow it from "Start here". It is the only source of rules for the video. Do not build from this README or from memory of the style.

## What is VIDEO.md?

`VIDEO.md` is a plain markdown file that describes one video editing style: how it looks, how it moves, how it sounds and how to build it. The one-line prompt points the agent at it.

| File | Who reads it | What it defines |
|------|--------------|-----------------|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How a page should look |
| `VIDEO.md` | Video agents | How a video should look, move and sound |

## Collection

Every style is tagged with each type of video it can make, so most styles sit under several types. Pick by the video you need, then by the look. The [site](https://videoaeo.com/awesome-videos-md/) has the same tags as filters, plus a Professional filter for styles drawn from well-known companies' videos (the Professional column in [`styles/index.md`](styles/index.md)).

| Type | Styles |
| --- | --- |
| Promo | [Neon UI](styles/neon-ui/), [Orb Showcase](styles/orb-showcase/), [Kinetic Swiss](styles/kinetic-swiss/), [Violet Glow](styles/violet-glow/), [Red Dot Poster](styles/red-dot-poster/), [Daylight Desktop](styles/daylight-desktop/), [Marble Flow](styles/marble-flow/), [Acid Tablet](styles/acid-tablet/), [Frosted Icon](styles/frosted-icon/), [Horizon Beam](styles/horizon-beam/), [Ripple Pill](styles/ripple-pill/), [Eclipse Orbit](styles/eclipse-orbit/), [Plum Frost](styles/plum-frost/), [Bounce Tiles](styles/bounce-tiles/), [Aurora Prompt](styles/aurora-prompt/), [Sunset Grain](styles/sunset-grain/), [Glyph Trail](styles/glyph-trail/), [Linen Focus](styles/linen-focus/), [Bento Pop](styles/bento-pop/), [Quiet Mono](styles/quiet-mono/), [Spectrum Edge](styles/spectrum-edge/), [Callout Walkthrough](styles/callout-walkthrough/), [Studio Screencast](styles/studio-screencast/), [Dusk Lounge](styles/dusk-lounge/), [Sage Flowchart](styles/sage-flowchart/), [Morph Type](styles/morph-type/), [Sky Hero](styles/sky-hero/), [Ember Cloud](styles/ember-cloud/), [Blush Glass](styles/blush-glass/), [Haze Canvas](styles/haze-canvas/), [Black Silk](styles/black-silk/), [White Studio](styles/white-studio/), [Icon Deck](styles/icon-deck/), [Wireframe Line](styles/wireframe-line/), [Primary Pop](styles/primary-pop/), [Candy Gradient](styles/candy-gradient/), [Ivory Player](styles/ivory-player/), [Doodle Mascot](styles/doodle-mascot/) |
| Product demo | [Neon UI](styles/neon-ui/), [Orb Showcase](styles/orb-showcase/), [Daylight Desktop](styles/daylight-desktop/), [Marble Flow](styles/marble-flow/), [Frosted Icon](styles/frosted-icon/), [Ripple Pill](styles/ripple-pill/), [Plum Frost](styles/plum-frost/), [Aurora Prompt](styles/aurora-prompt/), [Linen Focus](styles/linen-focus/), [Bento Pop](styles/bento-pop/), [Callout Walkthrough](styles/callout-walkthrough/), [Studio Screencast](styles/studio-screencast/), [Sage Flowchart](styles/sage-flowchart/), [Wallpaper Split](styles/wallpaper-split/), [Sky Hero](styles/sky-hero/), [Ember Cloud](styles/ember-cloud/), [Blush Glass](styles/blush-glass/), [Haze Canvas](styles/haze-canvas/), [Black Silk](styles/black-silk/), [Icon Deck](styles/icon-deck/), [Wireframe Line](styles/wireframe-line/), [Primary Pop](styles/primary-pop/), [Candy Gradient](styles/candy-gradient/), [Ivory Player](styles/ivory-player/), [Doodle Mascot](styles/doodle-mascot/), [Corner Sweep](styles/corner-sweep/) |
| Explainer (and tutorials) | [Glass 3D](styles/glass-3d/), [Grid Noir](styles/grid-noir/), [Mono Collage](styles/mono-collage/), [Red Dot Poster](styles/red-dot-poster/), [Kinetic Swiss](styles/kinetic-swiss/), [Neon UI](styles/neon-ui/), [Orb Showcase](styles/orb-showcase/), [Daylight Desktop](styles/daylight-desktop/), [Marble Flow](styles/marble-flow/), [Acid Tablet](styles/acid-tablet/), [Frosted Icon](styles/frosted-icon/), [Ripple Pill](styles/ripple-pill/), [Eclipse Orbit](styles/eclipse-orbit/), [Plum Frost](styles/plum-frost/), [Aurora Prompt](styles/aurora-prompt/), [Sunset Grain](styles/sunset-grain/), [Glyph Trail](styles/glyph-trail/), [Linen Focus](styles/linen-focus/), [Quiet Mono](styles/quiet-mono/), [Constellation Studio](styles/constellation-studio/), [Callout Walkthrough](styles/callout-walkthrough/), [Peach Panel](styles/peach-panel/), [Studio Screencast](styles/studio-screencast/), [Dusk Lounge](styles/dusk-lounge/), [Sage Flowchart](styles/sage-flowchart/), [Wallpaper Split](styles/wallpaper-split/), [Morph Type](styles/morph-type/), [Ember Cloud](styles/ember-cloud/), [Blush Glass](styles/blush-glass/), [Haze Canvas](styles/haze-canvas/), [Icon Deck](styles/icon-deck/), [Wireframe Line](styles/wireframe-line/), [Primary Pop](styles/primary-pop/), [Candy Gradient](styles/candy-gradient/), [Ivory Player](styles/ivory-player/), [Doodle Mascot](styles/doodle-mascot/), [Corner Sweep](styles/corner-sweep/) |
| Thought leadership | [Glass 3D](styles/glass-3d/), [Grid Noir](styles/grid-noir/), [Mono Collage](styles/mono-collage/), [Violet Glow](styles/violet-glow/), [Red Dot Poster](styles/red-dot-poster/), [Kinetic Swiss](styles/kinetic-swiss/), [Acid Tablet](styles/acid-tablet/), [Eclipse Orbit](styles/eclipse-orbit/), [Bounce Tiles](styles/bounce-tiles/), [Sunset Grain](styles/sunset-grain/), [Glyph Trail](styles/glyph-trail/), [Quiet Mono](styles/quiet-mono/), [Constellation Studio](styles/constellation-studio/), [Peach Panel](styles/peach-panel/), [Dusk Lounge](styles/dusk-lounge/), [Sage Flowchart](styles/sage-flowchart/), [Wallpaper Split](styles/wallpaper-split/), [Morph Type](styles/morph-type/), [Wireframe Line](styles/wireframe-line/), [Primary Pop](styles/primary-pop/), [Ivory Player](styles/ivory-player/), [Corner Sweep](styles/corner-sweep/) |
| Social short | [Glass 3D](styles/glass-3d/), [Grid Noir](styles/grid-noir/), [Mono Collage](styles/mono-collage/), [Violet Glow](styles/violet-glow/), [Red Dot Poster](styles/red-dot-poster/), [Kinetic Swiss](styles/kinetic-swiss/), [Neon UI](styles/neon-ui/), [Daylight Desktop](styles/daylight-desktop/), [Marble Flow](styles/marble-flow/), [Acid Tablet](styles/acid-tablet/), [Frosted Icon](styles/frosted-icon/), [Horizon Beam](styles/horizon-beam/), [Ripple Pill](styles/ripple-pill/), [Eclipse Orbit](styles/eclipse-orbit/), [Plum Frost](styles/plum-frost/), [Bounce Tiles](styles/bounce-tiles/), [Aurora Prompt](styles/aurora-prompt/), [Sunset Grain](styles/sunset-grain/), [Glyph Trail](styles/glyph-trail/), [Bento Pop](styles/bento-pop/), [Quiet Mono](styles/quiet-mono/), [Spectrum Edge](styles/spectrum-edge/), [Constellation Studio](styles/constellation-studio/), [Peach Panel](styles/peach-panel/), [Morph Type](styles/morph-type/), [Sky Hero](styles/sky-hero/), [Ember Cloud](styles/ember-cloud/), [Blush Glass](styles/blush-glass/), [Haze Canvas](styles/haze-canvas/), [Black Silk](styles/black-silk/), [White Studio](styles/white-studio/), [Icon Deck](styles/icon-deck/), [Primary Pop](styles/primary-pop/), [Candy Gradient](styles/candy-gradient/), [Doodle Mascot](styles/doodle-mascot/), [Corner Sweep](styles/corner-sweep/) |
| Testimonial | [Dusk Lounge](styles/dusk-lounge/), [Ivory Player](styles/ivory-player/) |

The types are defined in [`playbook.md`](playbook.md#video-types). Screenshots depend on the type: a promo, product demo or testimonial needs your real product assets; an explainer, tutorial, thought leadership video or social short can use just the general vibe of a style, with no screenshots.

### All styles

- [**Glass 3D**](styles/glass-3d/) - One glowing 3D glass object per shot on a near-black stage, one accent colour, words that glide out of a blur. Types: explainer, thought leadership, social short. Assets you send: none (logo optional). Needs: Claude and an image tool such as OpenArt. Sound effects and music included.

  Good for: Explainers and thought-leadership videos that tell a story through simple metaphors (a pile, a door, a figure on a pedestal). YouTube videos of 1 to 5 minutes. Not good for: Promos, product demos and testimonials: it never shows real screens, products or faces. Fast-cut shorts.

  <a href="styles/glass-3d/"><img src="styles/glass-3d/examples/preview.gif" width="420" alt="Glass 3D style"></a>

  ```
  Make a Glass 3D video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Grid Noir**](styles/grid-noir/) - A moody vertical explainer that swaps between grey graph-paper pages and black pages: one black and white cut-out object per shot, a handwritten script line over a bold sans line, one key phrase in red (a highlighter, or glowing on black) and a red and teal split on every edge, vertical 9:16. Types: explainer, social short, thought leadership. Assets you send: none (logo optional). Needs: Claude and an image tool such as OpenArt. Sound effects and music included.

  Good for: Short vertical explainers that break one idea into steps or reasons ("why your hook fails", "three signs..."). Thought-leadership shorts. Not good for: Promos, product demos and testimonials (no screens or real people). Long, calm videos: it is built to be fast.

  Inspired by: a vertical explainer reel by @rami.visualz. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/grid-noir/"><img src="styles/grid-noir/examples/preview.gif" width="240" alt="Grid Noir style (inspiration video)"></a>

  ```
  Make a Grid Noir video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Neon UI**](styles/neon-ui/) - Your product's own screens, buttons and logo glowing on a near-black stage lit by one brand colour, screens building out of glowing pixel blocks as the camera pushes from one to the next, 16:9. Types: promo, product demo, social short, explainer. Assets you send: 3 to 6 product screenshots and a logo for a promo or demo; none for a short or explainer in the general vibe. Needs: Claude only. Sound effects and music included.

  Good for: Software promos, launch videos and product demos that show the product's real screens. Social shorts and tutorials in the general vibe. Not good for: Thought leadership and testimonials. Anything without a product or screens to show. Non-software products.

  Inspired by: a product promo by [Earn Edits](https://earnedits.com). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/neon-ui/"><img src="styles/neon-ui/examples/preview.gif" width="420" alt="Neon UI style (inspiration video)"></a>

  ```
  Make a Neon UI video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Orb Showcase**](styles/orb-showcase/) - A deep stage tinted with your brand colour and a giant glowing orb: app-icon bubbles inside it beside a list of the jobs your product handles, then a dome of light over your dashboard, light-mode screens tilting past in 3D, big closing words and your web address typing into a pill, 16:9. Types: promo, product demo, explainer. Assets you send: 5 to 10 product screenshots, a logo and the list of jobs for a promo or demo; just the list of steps for an explainer in the general vibe. Needs: Claude only. Sound effects and music included.

  Good for: Promos for software that replaces a pile of tools ("one place for X, Y and Z"), product overviews, and tutorials in the general vibe. Not good for: Thought leadership, social shorts and testimonials. Single-feature products with few screens. Videos under about 45 seconds.

  Inspired by: a promo for Taskip by [Taskip](https://taskip.net). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/orb-showcase/"><img src="styles/orb-showcase/examples/preview.gif" width="420" alt="Orb Showcase style (inspiration video)"></a>

  ```
  Make an Orb Showcase video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Mono Collage**](styles/mono-collage/) - Surreal black and white photo cut-outs on warm off-white paper, one big word at a time, one accent colour, vertical 9:16. Types: social short, explainer, thought leadership. Assets you send: none (logo optional). Needs: Claude and an image tool such as OpenArt. Sound effects and music included.

  Good for: Short vertical arguments and explainers: a claim, a contrast, a list of three, a turn. Thought-leadership shorts from a blog post. Not good for: Promos, product demos and testimonials (no screens, products or clear faces). Long videos.

  Inspired by: a short vertical promo by [Solution Wagon](https://www.solutionwagon.com). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/mono-collage/"><img src="styles/mono-collage/examples/preview.gif" width="240" alt="Mono Collage style (inspiration video)"></a>

  ```
  Make a Mono Collage video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Violet Glow**](styles/violet-glow/) - Bold white words that glow on a near-black violet stage, a key word selected with a violet bar, dark chrome icon badges drifting in and out of focus, and the frame zooming out into a post card on a social feed, vertical 9:16. No interface screens. Types: social short, thought leadership, promo teaser. Assets you send: none (logo optional). Needs: Claude; an image tool (OpenArt) for the badges is strongly recommended. Sound effects and music included.

  Good for: Very short, punchy vertical videos (under about 30 seconds): one idea, a hook, a quick promo with a few screenshots. Not good for: Product demos, longer explainers and testimonials. It flashes screens for only 2 to 3 seconds and can't teach at length.

  Inspired by: a vertical short by another creator. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/violet-glow/"><img src="styles/violet-glow/examples/preview.gif" width="240" alt="Violet Glow style example video"></a>

  ```
  Make a Violet Glow video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Red Dot Poster**](styles/red-dot-poster/) - Fast editorial poster reel: black and white cut-outs in front of one big red circle, on grey posters and black pages, with tiny print labels and a huge blurred word, cutting about every 1.4 seconds, vertical 9:16. Types: social short, explainer, thought leadership, promo. Assets you send: none (for a promo: product shots or screenshots and a logo). Needs: Claude. An image tool such as OpenArt is optional. Sound effects and music included.

  Good for: Punchy vertical shorts with one idea: a claim, a reframe, a quick list. Promos for physical products or personal brands with real photos. Not good for: Product demos (cuts are too fast to show steps) and testimonials. Long or calm videos.

  Inspired by: a vertical editorial reel by Miracle Studios. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/red-dot-poster/"><img src="styles/red-dot-poster/examples/preview.gif" width="240" alt="Red Dot Poster style (inspiration video)"></a>

  ```
  Make a Red Dot Poster video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Kinetic Swiss**](styles/kinetic-swiss/) - A beat-cut motion reel in near-black, signal red and off-white: one flat graphic idea per shot (a huge word, geometric shapes, a dashboard that counts up, red blobs, rows of sliding type) under a technical HUD with a running timecode, vertical 9:16 or any size. Types: promo, social short, explainer, thought leadership. Assets you send: none (for a promo: 2 to 4 product screenshots and your real figures). Needs: Claude only. Sound effects and music included.

  Good for: Beat-cut promos and launch reels, social shorts with one bold message, and short explainers driven by numbers. Not good for: Product demos and tutorials (no time to walk through steps), testimonials, and long talking explainers.

  Inspired by: a motion showreel by another creator. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/kinetic-swiss/"><img src="styles/kinetic-swiss/examples/preview.gif" width="240" alt="Kinetic Swiss style (inspiration video)"></a>

  ```
  Make a Kinetic Swiss video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Daylight Desktop**](styles/daylight-desktop/) - A bright, calm software promo: off-white pages where one short line writes itself, taking turns with your light-mode screens floating on a soft painted wallpaper, a cursor clicking through them and the camera pushing in until one button or line fills the frame, 16:9. Types: promo, product demo, explainer, social short. Assets you send: promo and demo, 4 to 8 light-mode screen recordings or screenshots and a logo; explainer and social short, none in general vibe. Needs: Claude and free tools (OpenArt optional, for the wallpaper). Professional: yes.

  Good for: Feature launches, product promos and click-through demos of light-mode software. Tutorials and social shorts in the general vibe. Not good for: Thought leadership and testimonials, dark-mode products, hardware, loud hype-heavy brands.

  Inspired by: [Introducing Notion Notetaker](https://www.youtube.com/watch?v=cpGUz4a8W1A) by Notion. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/daylight-desktop/"><img src="styles/daylight-desktop/examples/preview.gif" width="420" alt="Daylight Desktop style (example video)"></a>

  ```
  Make a Daylight Desktop video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Marble Flow**](styles/marble-flow/) - A calm, bright software launch film: grain-textured coloured marbles roll along soft white paths across a pale grey world and land in your product as avatars, tasks and timeline bars, black and white photo cut-outs (a pointing hand, a plant), one loud navy collage of "chaos" near the start, and one continuous camera with no hard cuts, 16:9. Types: promo, product demo, explainer, social short. Assets you send: promo and demo, 4 to 8 product screenshots and a logo; explainer and social short, none in the general vibe. Needs: Claude and free tools (OpenArt optional, for the collage stickers, marbles and photo cut-outs; Blender optional, for the closing fly-over). Professional: yes. Sound effects and music included.

  Good for: Software promos and launch films, product demos that tour several views (list, board, calendar, timeline), workflow explainers, 45 to 90 seconds. Not good for: Thought leadership, testimonials, faces, and fast social hooks under about 20 seconds.

  Inspired by: [Meet Asana, your work manager. But better.](https://www.youtube.com/watch?v=jY0-gsNImlk) by Asana. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/marble-flow/"><img src="styles/marble-flow/examples/preview.gif" width="420" alt="Marble Flow style example"></a>

  ```
  Make a Marble Flow video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Acid Tablet**](styles/acid-tablet/) - A loud vertical beat-cut reel in acid lime, black and signal red: a black tablet in the middle of the frame where a percentage counts up beat by beat, black and white macro photos (an eye, glasses) and black face silhouettes on red swapping in, giant numerals bleeding off the lime page behind, 9:16. Types: social short, promo (teaser), thought leadership, explainer. Assets you send: none (for a promo: a logo and your real figures). Needs: Claude; an image tool such as OpenArt is recommended for the macro photos. Sound effects and music included.

  Good for: Vertical shorts and teaser promos built around one number or a countdown. Bold one-claim hooks. Not good for: Product demos, long explainers and testimonials. Anything past about 30 seconds.

  Inspired by: a vertical reel by another creator. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/acid-tablet/"><img src="styles/acid-tablet/examples/preview.gif" width="240" alt="Acid Tablet style (inspiration video)"></a>

  ```
  Make an Acid Tablet video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Frosted Icon**](styles/frosted-icon/) - A calm, airy launch teaser: single words blur up one at a time on a pale lavender-white page, key words in a soft blue gradient, one frosted glass 3D icon floats between them, a hand cursor taps it and the camera pushes through into a white product panel, 16:9. Types: promo, social short, product demo, explainer. Assets you send: promo, a logo and 1 to 3 light-mode screenshots; demo, a screenshot per step; short and explainer, none in general vibe. Needs: Claude; an image tool such as OpenArt is recommended for the glass icon. Sound effects and music included.

  Good for: Short feature teasers, launch promos and app loops built on a three-word promise. Not good for: Thought leadership, long explainers, testimonials, loud or dark brands.

  Inspired by: a teaser by Zelios. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/frosted-icon/"><img src="styles/frosted-icon/examples/preview.gif" width="420" alt="Frosted Icon style (inspiration video)"></a>

  ```
  Make a Frosted Icon video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Horizon Beam**](styles/horizon-beam/) - A short cinematic logo reveal in deep night blue: frosted glass app panels under a cold beam curve round into a bracelet, a magenta flare sweeps through, they collapse into a white four-point star that becomes the logo mark, and the name fades up over a glowing planet horizon, 16:9. Types: promo (teaser, logo reveal), social short. Assets you send: a logo, the name and one tagline; screenshots only if the panels show the product. Needs: Claude only (OpenArt optional for the panel faces). Sound effects and music included.

  Good for: Launch teasers, logo reveals, end cards and openers for longer videos. Not good for: Product demos, explainers, thought leadership, testimonials, light brands.

  Inspired by: a product reveal by Zelios. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/horizon-beam/"><img src="styles/horizon-beam/examples/preview.gif" width="420" alt="Horizon Beam style (inspiration video)"></a>

  ```
  Make a Horizon Beam video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Ripple Pill**](styles/ripple-pill/) - A bright product promo in white and electric blue: a big word on a crosshair grid, a blue pill counter wrapped in soft concentric ripples counting up, an app tile pulling in lines from both sides over drifting rows of question chips, a royal blue page with a tilted product panel and a cursor, and a closing sentence that types out with key words in blue, 16:9. Types: promo, product demo, explainer, social short. Assets you send: promo, a logo, 1 to 3 screenshots and your real figure; demo, a screenshot per step; explainer and short, none in general vibe. Needs: Claude only. Sound effects and music included.

  Good for: Developer tool and AI product promos with a big number and one clear claim. Short feature demos. Not good for: Thought leadership, testimonials, long tutorials, warm or dark brands.

  Inspired by: a promo for Backboard.io by [beliv8 motion](https://dribbble.com/beliv8motion). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/ripple-pill/"><img src="styles/ripple-pill/examples/preview.gif" width="420" alt="Ripple Pill style (inspiration video)"></a>

  ```
  Make a Ripple Pill video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Eclipse Orbit**](styles/eclipse-orbit/) - An abstract idea film on pure black lit only by hot pink light: a crescent planet edge, an eclipse ring framing tiny lower-case words, a field of soft glowing spheres, a comet streaking through a haze of colour, and coloured planets locking into orbit around a glowing ring that holds the key word, 16:9. Types: thought leadership, explainer, promo (teaser), social short. Assets you send: none (for a promo: a logo and the product name). Needs: Claude only. Sound effects and music included.

  Good for: Thought-leadership openers, "why now" and vision films, abstract teasers for AI and deep-tech products. Not good for: Product demos, testimonials, anything that must show the product, long explainers.

  Inspired by: a short film by another creator. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/eclipse-orbit/"><img src="styles/eclipse-orbit/examples/preview.gif" width="420" alt="Eclipse Orbit style (inspiration video)"></a>

  ```
  Make an Eclipse Orbit video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Plum Frost**](styles/plum-frost/) - A fast AI-product promo that swings between a deep plum stage, where huge words glow white and magenta and a counter spins inside neon rings, and a pale icy stage, where frosted glass cards, an Ask AI bar and a sparkle button float at an angle and a phrase multiplies into a drifting word cloud, 16:9. Types: promo, product demo, social short, explainer. Assets you send: promo, a logo and 3 to 6 screenshots; demo, a screenshot per step; short and explainer, none in general vibe. Needs: Claude only. Sound effects and music included.

  Good for: AI product and feature launches, SaaS and agency promos, prompt-and-result demos. Not good for: Testimonials, quiet thought leadership, long tutorials.

  Inspired by: a promo by lolkiy. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/plum-frost/"><img src="styles/plum-frost/examples/preview.gif" width="420" alt="Plum Frost style (inspiration video)"></a>

  ```
  Make a Plum Frost video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Bounce Tiles**](styles/bounce-tiles/) - A 3D motion-design reel in deep plum and violet: a small glowing ball bounces across a dark floor of square tiles, every tile it touches lifts and lights up violet and pink, and the tiles rebuild into a ring of petals, a staircase, a wave and a twisting tower while short white phrases build word by word, 16:9. Types: promo (teaser, brand reel), thought leadership (manifesto), social short. Assets you send: none (for a promo: a logo and your web address). Needs: Claude; Blender (free) recommended for the 3D. Sound effects and music included.

  Good for: Brand and agency reels, launch teasers, manifesto and values films. Not good for: Product demos, testimonials, detailed explainers, light or playful brands.

  Inspired by: a motion reel by [Neuronfx](https://neuronfx.gumroad.com). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/bounce-tiles/"><img src="styles/bounce-tiles/examples/preview.gif" width="420" alt="Bounce Tiles style (inspiration video)"></a>

  ```
  Make a Bounce Tiles video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Aurora Prompt**](styles/aurora-prompt/) - A fast, glossy AI launch: a pure black stage with soft aurora light pooling at its edges, huge white verbs that land from a blur and overflow the frame, and a dark chat box where a request types, the product thinks, connects tools and answers, with light-mode cards and phones bursting in between, 16:9. Types: promo, product demo, social short, explainer. Assets you send: promo, 3 to 6 product screenshots, a logo and the chat steps; demo, a screenshot of every step; social short and explainer, none in general vibe. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Launches and promos of AI features, agents and integrations; product demos told as a chat; 30 to 60 second social cuts. Not good for: Thought leadership, testimonials, calm or serious topics, long tutorials.

  Inspired by: [Announcing Lovable Growth Tools](https://www.youtube.com/watch?v=EOxxULOG8SI) by Lovable. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/aurora-prompt/"><img src="styles/aurora-prompt/examples/preview.gif" width="420" alt="Aurora Prompt style (inspiration video)"></a>

  ```
  Make an Aurora Prompt video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Sunset Grain**](styles/sunset-grain/) - A warm, playful launch film: big grainy gradients the colour of a sunset swell up from the edges of a cream page and fill soft shapes (a heart, a star, a ring), huge soft-gradient words, glossy pink bubbles, a counter that runs up beside a glowing line, and your screens floating in a glowing halo frame, 16:9. Types: promo, social short, thought leadership, explainer. Assets you send: promo, 3 to 6 screenshots and a logo; social short, thought leadership and explainer, none. Needs: Claude and free tools (Blender optional, for the bubbles). Professional: yes. Sound effects and music included.

  Good for: Launches, big announcements and brand promos with energy; social shorts; thought-leadership hooks built on one bold claim and a number. Not good for: Serious or regulated topics, testimonials, long product walkthroughs.

  Inspired by: [Lovable 2.0 is here](https://www.youtube.com/watch?v=xDwR1_vrIg8) by Lovable. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/sunset-grain/"><img src="styles/sunset-grain/examples/preview.gif" width="420" alt="Sunset Grain style (inspiration video)"></a>

  ```
  Make a Sunset Grain video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Glyph Trail**](styles/glyph-trail/) - A quiet, premium brand film on a deep plum stage: one small serif line with its key phrase in red, while tiny glyphs in red, blue, pink and white flow round it as trails, rings, crossing ribbons and dot-matrix words, with frosted prompt bars and pale chart cards tilting in, 16:9. Types: promo, thought leadership, explainer, social short. Assets you send: none (promo: a logo and 1 or 2 example prompts). Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Short brand films and announcements, thought leadership with one line per beat, AI and data messages. Not good for: Product demos, testimonials, long videos, fast hype edits.

  Inspired by: [HubSpot: One Platform for ChatGPT, Claude, Copilot and Gemini](https://www.youtube.com/watch?v=3-MFiaNsSlM) by HubSpot. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/glyph-trail/"><img src="styles/glyph-trail/examples/preview.gif" width="420" alt="Glyph Trail style (inspiration video)"></a>

  ```
  Make a Glyph Trail video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Linen Focus**](styles/linen-focus/) - A calm, editorial product demo in one continuous take on a warm linen page: sentences assemble word by word on offset baselines and settle into one line with one word in terracotta, and the camera glides in on one part of your light screen while the rest fades to a ghost under a bold headline, 16:9. Types: product demo, promo, explainer. Assets you send: demo and promo, 3 to 5+ light-mode screenshots and a logo; explainer, none in general vibe. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Product demos and feature or integration launches that walk through 3 to 5 moments in an app. Not good for: Thought leadership with no product, testimonials, dark-mode products, social hooks under 15 seconds.

  Inspired by: [HubSpot is the first CRM to launch a connector for Claude](https://www.youtube.com/watch?v=zTjCtbJiSAs) by HubSpot. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/linen-focus/"><img src="styles/linen-focus/examples/preview.gif" width="420" alt="Linen Focus style (inspiration video)"></a>

  ```
  Make a Linen Focus video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Bento Pop**](styles/bento-pop/) - A bright, fast product launch on an electric violet gradient: a key word in a white highlight pill, slides flying past in depth, an extreme close-up of a slide being edited, a prompt box that sends and builds, and a finale of rounded lilac, white and lime bento tiles springing in, each with one bold verb, 16:9. Types: promo, product demo, social short. Assets you send: promo, 6 to 12 screenshots or exports, a logo and 4 to 6 verbs; demo, a screenshot of every step; social short, none in general vibe. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Launches and promos for creative, design and productivity tools; prompt-to-result demos; 15 to 30 second social cuts. Not good for: Thought leadership, testimonials, serious topics, products with no visual output.

  Inspired by: [Pitch Agent: On-brand AI presentations made for professionals](https://www.youtube.com/watch?v=sFP0JFVk6vs) by Pitch. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/bento-pop/"><img src="styles/bento-pop/examples/preview.gif" width="420" alt="Bento Pop style (inspiration video)"></a>

  ```
  Make a Bento Pop video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Quiet Mono**](styles/quiet-mono/) - A minimal black and white launch: one small line alone in the middle of a near-white page with a faint grid, told by changing one word at a time (it types, swaps, turns into a sound wave or gains a tiny app icon), a ticker of labels, and a black circle that grows to flip the page to a dot grid. No colour, 16:9. Types: promo (teaser), thought leadership, social short, explainer. Assets you send: none (promo teaser: a logo and one screenshot). Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Understated launches and teasers, thought leadership built on one idea, social shorts, list-building explainers. Not good for: Product demos, testimonials, loud or playful brands, anything that needs colour.

  Inspired by: [Introducing Ask Attio](https://www.youtube.com/watch?v=HSVVMgExV9U) by Attio. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/quiet-mono/"><img src="styles/quiet-mono/examples/preview.gif" width="420" alt="Quiet Mono style (inspiration video)"></a>

  ```
  Make a Quiet Mono video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Spectrum Edge**](styles/spectrum-edge/) - A short, sleek teaser on near-black: a band of prism light (teal, lime, amber and coral, or the brand's own colours) runs round the edge of one rounded search or prompt field, the feature name glows as neon outline type, the camera swoops past a tilted button, a dark answer page streams in at an angle and light streaks sweep across, 16:9. Types: promo (teaser), social short. Assets you send: promo teaser, a logo, the feature name, one question and a screenshot of its answer; social short, none in general vibe. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Teasers and short promos (10 to 20 seconds) for AI, search or assistant features; social shorts. Not good for: Long videos, product demos with many steps, thought leadership, testimonials, light-mode products.

  Inspired by: [Meet AI Mode: Try a whole new way to search](https://www.youtube.com/watch?v=0uVRHl9gAco) by Google. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/spectrum-edge/"><img src="styles/spectrum-edge/examples/preview.gif" width="420" alt="Spectrum Edge style (inspiration video)"></a>

  ```
  Make a Spectrum Edge video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Constellation Studio**](styles/constellation-studio/) - A face-led long explainer: a presenter in a dark home studio lit by cyan and amber strips, cut with a near-black stage where a violet glow rises from one corner and a glowing sphere with a star mesh stands for "the system"; ideas build around it as brackets to label chips, grids of violet squares, numbered panels and tip cards, in numbered chapters, 16:9. You choose how much face (Light about 20% to All). Types: explainer, thought leadership, social short. Assets you send: none (logo optional). Needs: Claude and HeyGen for the presenter (free fallback: no face). Drawing kit, sound effects and music included.

  Good for: Explainers and tutorials that break a system into parts (how an algorithm works, why something spreads), thought-leadership talks, 8 to 20 minutes. Not good for: Product demos and promos that show real screens, bright or playful brands, testimonials.

  Inspired by: [How Social Media Algorithms Actually Work (And How to Beat Them)](https://www.youtube.com/watch?v=8cQidXgtGmU) by Kallaway. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/constellation-studio/"><img src="styles/constellation-studio/examples/preview.gif" width="420" alt="Constellation Studio style (inspiration video)"></a>

  ```
  Make a Constellation Studio video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Callout Walkthrough**](styles/callout-walkthrough/) - A long, presenter-led software tutorial: your HeyGen face in a warm home office, your screen recordings on a dark stage where everything but the target dims and a yellow box traces round it with a line to a typing caption, example pills, a face card at the edge, wedge-wipe chapter openers and dark mono title cards, opened by a split screen of options getting ticks and crosses, 16:9. Types: product demo, explainer, promo. Assets you send: demo, a screen recording of every step; promo, 2 to 4 feature recordings and a logo; explainer, none in general vibe. Needs: Claude and HeyGen for the presenter (you pick Light, Medium or Heavy face). Kit code, sound effects and music included.

  Good for: Tutorials, product demos and how-to walkthroughs of software with chapters, 5 to 25 minutes. Not good for: Short punchy promos, brand films, thought leadership with nothing on screen, social shorts.

  Inspired by: [Learn 80% of Claude in Under 20 Minutes](https://www.youtube.com/watch?v=z9rdrNrkvDY) by Jeff Su. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/callout-walkthrough/"><img src="styles/callout-walkthrough/examples/preview.gif" width="420" alt="Callout Walkthrough style (inspiration video)"></a>

  ```
  Make a Callout Walkthrough video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Peach Panel**](styles/peach-panel/) - A warm, calm, face-led explainer: a presenter in a cosy, dimly lit room with bold white lists, ticks and bars beside them, cut with light grey boards where line drawings fill with colour, comparison tables fill in column by column and soft peach panels hold dark pill rows, with the presenter in a rounded card beside every board, 16:9. Types: explainer, thought leadership, social short. Assets you send: none, just the real figures for any table. Needs: Claude and HeyGen for the presenter (pick a light, medium or heavy face plan to set the cost; OpenArt optional). Working kit included. Sound effects and music included.

  Good for: Explainers that compare options or walk through numbers step by step (money, legal, health, career), 8 to 20 minutes. Not good for: Software demos, hype promos, fast social hooks.

  Inspired by: [Accountant Explains: Never Finance A Car This Way](https://www.youtube.com/watch?v=VqVMKTNOHVA) by Nischa. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/peach-panel/"><img src="styles/peach-panel/examples/preview.gif" width="420" alt="Peach Panel style (inspiration video)"></a>

  ```
  Make a Peach Panel video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Studio Screencast**](styles/studio-screencast/) - A long-form software tutorial where the raw screen carries the video: a presenter in a dark, warm studio with the product's name across their chest, a quick preview of the finished results on a grey mat, then minute-long full-bleed light-mode recordings with only a soft yellow cursor spot, file windows that swing in from the right in 3D, short full-frame face spots between sections and a red-slashed follow strip. No callouts, captions or cards, 16:9. Types: product demo, explainer, promo. Assets you send: demo, a screen recording of every step, the logo and a screenshot of each file named; promo, 4 to 6 result clips plus the step recordings; explainer, none in general vibe. Needs: Claude; HeyGen for the face (light, about 15%, recommended). Sound effects and music included.

  Good for: Long product tutorials and "do this with me" demos, 6 to 15 minutes, where the result on screen is the payoff. Not good for: Short promos, social shorts, talking-head opinion pieces, dense how-tos that need callouts.

  Inspired by: [How to Use Gemini for Business](https://www.youtube.com/watch?v=yP1itqkFJEY) by Kevin Stratvert. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/studio-screencast/"><img src="styles/studio-screencast/examples/preview.gif" width="420" alt="Studio Screencast style (inspiration video)"></a>

  ```
  Make a Studio Screencast video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Dusk Lounge**](styles/dusk-lounge/) - A long, face-led documentary explainer: the presenter seated like an interview in a warm living room at dusk with violet light on the wall, from two angles, for about half the video, cut with frosted-glass beats on violet, cyan and teal gradients (giant letter tiles, teal icon networks, a typing prompt box, a letter ring), a frosted 3D chapter stack, word-by-word key-line captions and warm stock clips, 16:9. You pick how much face (light, medium or heavy). Types: thought leadership, explainer, promo, testimonial. Assets you send: a HeyGen twin or your own footage; promo, a logo and 2 to 4 screenshots; testimonial, real interview footage. Needs: Claude and HeyGen for the presenter (OpenArt optional). Every graphic beat is ready as code in `kit/`. Sound effects and music included.

  Good for: Thought leadership, big-picture explainers, brand films and interview-style testimonials, 8 to 20 minutes. Not good for: Step-by-step software tutorials, cheap fast shorts.

  Inspired by: [You're Not Behind (Yet): Learn AI Agents in 13 Minutes](https://www.youtube.com/watch?v=P5sKKnWCvzk) by Sandeep Swadia. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/dusk-lounge/"><img src="styles/dusk-lounge/examples/preview.gif" width="420" alt="Dusk Lounge style (inspiration video)"></a>

  ```
  Make a Dusk Lounge video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Sage Flowchart**](styles/sage-flowchart/) - A soft, considered, face-led technical explainer: a presenter in a warm, sunlit room (you pick a light, medium or heavy face plan), cut with off-white pages where a flowchart builds itself in sage green, off-white terminal and code cards stacking on a sage background with faint wavy lines, serif section titles and a terracotta bar chart beside the presenter, 16:9. Types: explainer, product demo, thought leadership, promo. Assets you send: none; demo and promo, the real commands, settings or screens. Needs: Claude and HeyGen for the presenter. Professional: yes. Sound effects, music and a working drawing kit included.

  Good for: Explaining how a feature or system works, developer explainers, feature launches, 3 to 10 minutes. Not good for: Hype promos, emotional brand films, long click-by-click tutorials, social shorts.

  Inspired by: [How auto mode works with Claude Code](https://www.youtube.com/watch?v=b8SV4U6fEIc) by Claude. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/sage-flowchart/"><img src="styles/sage-flowchart/examples/preview.gif" width="420" alt="Sage Flowchart style (inspiration video)"></a>

  ```
  Make a Sage Flowchart video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Wallpaper Split**](styles/wallpaper-split/) - A bright, modern creator tutorial: everything sits on a vivid amber, pink, cyan and violet gradient wallpaper; black line icons pop into a white card and fly into a title beside the presenter in a tall rounded frame, then white slides (comparison tables with ticks, branching lines, wireframe sketches) and screen recordings take the frame with the presenter in a small corner card, 16:9. Face-led: you pick how much HeyGen face to use (Light, Medium, Heavy or Full). Types: explainer, product demo, thought leadership. Assets you send: demo, a screen recording of every step; explainer, none in general vibe. Needs: Claude and HeyGen for the presenter. Drawing kit, sound effects and optional music included.

  Good for: Tutorials and reviews of apps and AI tools, plan comparisons, product walkthroughs, 8 to 20 minutes. Not good for: Calm or cinematic topics, brand films, vertical-first shorts.

  Inspired by: [Starting a Solo AI Business Using The New X Subscription](https://www.youtube.com/watch?v=F3MEjYzc1OY) by Paul J Lipsky. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/wallpaper-split/"><img src="styles/wallpaper-split/examples/preview.gif" width="420" alt="Wallpaper Split style (inspiration video)"></a>

  ```
  Make a Wallpaper Split video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Morph Type**](styles/morph-type/) - Launch teasers told in words: one short white line at a time on a near-black stage, each key word acting out what it means (it types, tears, sharpens from pixels, scatters into place), small glowing product moments between, a price line and gradient product names to close, 16:9. Types: promo, social short, explainer, thought leadership. Assets you send: Promo: 6 to 12 product screenshots or recordings (1600 px+), the app icon or logo, the offer line. Others: none in general vibe. Needs: Claude and free tools (OpenArt optional, for hand shots). Professional: yes. Sound effects and music included.

  Good for: Launch teasers, feature or bundle announcements, "everything you can do" promos, 20 to 45 seconds. Not good for: Step-by-step demos, testimonials, long explainers, anything needing more than about six words on screen.

  Inspired by: an Apple Creator Studio film by [Apple](https://www.apple.com). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/morph-type/"><img src="styles/morph-type/examples/preview.gif" width="420" alt="Morph Type style (inspiration video)"></a>

  ```
  Make a Morph Type video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Sky Hero**](styles/sky-hero/) - Airy product hero films: a near-white stage with a faint sky-blue wash, one thin line at a time with a key word in a soft blue gradient, and the product gliding, opening and turning in the air between lines, with macro close-ups of its finish, 16:9. Types: promo, product demo, social short. Assets you send: Promo and demo: 3 to 6 product photos on a plain background (2000 px+) or a 3D model, a logo, the real feature figures. Social short: none in general vibe. Needs: Claude and free tools (Blender or OpenArt recommended for the product moves). Professional: yes. Sound effects and music included.

  Good for: Product launches and feature roll calls for physical or very visual products, 30 to 60 seconds. Not good for: Talking points, tutorials, testimonials, anything without a strong hero product picture.

  Inspired by: a MacBook Air film by [Apple](https://www.apple.com). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/sky-hero/"><img src="styles/sky-hero/examples/preview.gif" width="420" alt="Sky Hero style (inspiration video)"></a>

  ```
  Make a Sky Hero video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Ember Cloud**](styles/ember-cloud/) - Warm launch films for AI and workflow tools: a drifting orange and red watercolour sky with a white prompt card that types a request, then a calm light-grey canvas where steps list, options roll, nodes spread and results land, 16:9. Types: promo, product demo, explainer, social short. Assets you send: Promo: 4 to 8 real results (1080 px+), 2 or 3 screenshots, a logo, the request. Demo: each step. Explainer and social short: none in general vibe. Needs: Claude and free tools (OpenArt optional, for the sky). Professional: yes. Sound effects and music included.

  Good for: AI and automation launches, "type a request, get a result" demos, 30 to 60 seconds. Not good for: Thought leadership, testimonials, physical products, long tutorials.

  Inspired by: an Eleven Creative launch film by [ElevenLabs](https://elevenlabs.io). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/ember-cloud/"><img src="styles/ember-cloud/examples/preview.gif" width="420" alt="Ember Cloud style (inspiration video)"></a>

  ```
  Make an Ember Cloud video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Blush Glass**](styles/blush-glass/) - Soft use-case films: a blush-pink gradient stage, frosted white glass pills and cards, a big pointer cursor pressing an orange-red send button, then the results as calm footage in rounded frames with italic serif captions, phone clips side by side and a chat where the result is sent, 16:9. Types: promo, product demo, explainer, social short. Assets you send: Promo: 6 to 12 result photos or clips (1920 px+), a recording of the result page, a logo, the request. Demo: each step. Explainer and social short: none in general vibe. Needs: Claude and free tools (OpenArt optional, for result footage). Professional: yes. Sound effects and music included.

  Good for: Use-case promos for AI tools and integrations, partner announcements, one workflow from request to result, 30 to 60 seconds. Not good for: Thought leadership, testimonials, abstract brand films, anything without a real result to show.

  Inspired by: a Claude x Higgsfield MCP launch film by [Higgsfield](https://higgsfield.ai). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/blush-glass/"><img src="styles/blush-glass/examples/preview.gif" width="420" alt="Blush Glass style (inspiration video)"></a>

  ```
  Make a Blush Glass video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Haze Canvas**](styles/haze-canvas/) - Design-tool launch films: a pale lilac, sky and mint haze, a ring of photos orbiting one word, then an editor where a black dot cursor selects things (a thin blue frame with handles snaps on), types a request into a chip, and big editorial pages restyle, 16:9. Types: promo, product demo, explainer, social short. Assets you send: Promo: editor screenshots, 3 to 5 example pages (1920 px+), 8 to 15 pictures, a logo. Demo: each step before and after. Explainer and social short: none in general vibe. Needs: Claude and free tools (OpenArt optional, for editorial pictures). Professional: yes. Sound effects and music included.

  Good for: Launches and demos of design, website and creative tools, 45 to 90 seconds. Not good for: Thought leadership, testimonials, products with no visual output, hooks under about 20 seconds.

  Inspired by: a Wix Harmony launch film by [Wix](https://www.wix.com). Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/haze-canvas/"><img src="styles/haze-canvas/examples/preview.gif" width="420" alt="Haze Canvas style (inspiration video)"></a>

  ```
  Make a Haze Canvas video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Black Silk**](styles/black-silk/) - Dark launch teasers for software: black satin folds drifting behind dark glass interface pieces in macro close-up (a command bar typing, results, an icon grid, a voice bar), ending on pure black with tiny monospace capitals switching on the beat, 16:9. Types: promo, social short, product demo. Assets you send: Promo: 4 to 8 dark-mode screenshots (1600 px+), the app icon, 3 to 6 two-word feature names, the launch line. Demo: each step. Social short: none in general vibe. Needs: Claude and free tools (OpenArt optional, for the satin). Professional: yes. Sound effects and music included.

  Good for: Launch teasers, new versions and feature drops for software, 25 to 45 seconds. Not good for: Bright or friendly brands, tutorials, testimonials, products with no interface.

  Inspired by: [New Raycast, Coming 2026](https://www.youtube.com/watch?v=Mi173xGb0ZA) by Raycast. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/black-silk/"><img src="styles/black-silk/examples/preview.gif" width="420" alt="Black Silk style (inspiration video)"></a>

  ```
  Make a Black Silk video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**White Studio**](styles/white-studio/) - Short live-action spots: one person with a laptop in a seamless pale grey studio while their request types beside them in big white words, the result building on the laptop over their shoulder, the studio filled with their world, a full-frame texture and one closing line, 16:9. Types: promo, social short. Assets you send: your own footage of a person (3 to 5 clips) or one photo of them to generate from, a recording of the result, a logo, the sentence they type. Needs: Claude, free tools and footage of a person (your own, or a video tool such as OpenArt). Professional: yes. Sound effects and music included.

  Good for: Short brand spots and social ads, 10 to 20 seconds. Not good for: Long demos, tutorials, explainers, testimonials that need speech, anything over about 30 seconds.

  Inspired by: [Type It, Create It: Build with AI Tools from Squarespace](https://www.youtube.com/watch?v=U2ZPYdsyFpI) by Squarespace. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/white-studio/"><img src="styles/white-studio/examples/preview.gif" width="420" alt="White Studio style (inspiration video)"></a>

  ```
  Make a White Studio video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Icon Deck**](styles/icon-deck/) - A launch film in two worlds: chunky rounded icon tiles with a thick edge fan out, flip and spin into rings on a deep plum stage under one bold white headline, then your product plays inside a plum-framed tablet on a pale blush stage, 16:9. Types: promo, product demo, explainer, social short. Assets you send: promo, a screen recording of each feature and a logo; demo, a recording of the flow; explainer and short, none in general vibe. Needs: Claude only (Blender optional for the best tiles). Professional: yes. Sound effects and music included.

  Good for: Feature-by-feature software launches and promos, web app demos, explainers built around a few icons, 60 to 150 seconds. Not good for: Thought leadership, testimonials, faces, very short vertical hooks.

  Inspired by: [Meet Rippling Spend](https://www.youtube.com/watch?v=4ohl9Pazeec) by Rippling. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/icon-deck/"><img src="styles/icon-deck/examples/preview.gif" width="420" alt="Icon Deck style (inspiration video)"></a>

  ```
  Make an Icon Deck video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Wireframe Line**](styles/wireframe-line/) - A calm technical film drawn in hairlines: pale blue and mint lines draw themselves into browser frames, boxes and shapes on an off-white page, the camera glides over a blueprint, a few cells fill with a cyan-to-violet gradient and lift, and the middle third turns charcoal, 16:9. Types: promo, product demo, explainer, thought leadership. Assets you send: promo and demo, screenshots to trace into wireframes and a logo; explainer and thought leadership, none. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Promos and explainers for tools that build or organise things (websites, data, workflows, developer and no-code products), with or without a voice. Not good for: Testimonials, faces, emotional stories, fast vertical shorts.

  Inspired by: [Introducing Webflow CMS](https://www.youtube.com/watch?v=w22rNRCoV7Y) by Webflow. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/wireframe-line/"><img src="styles/wireframe-line/examples/preview.gif" width="420" alt="Wireframe Line style (inspiration video)"></a>

  ```
  Make a Wireframe Line video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Primary Pop**](styles/primary-pop/) - A loud, cheerful flat-illustration explainer: full-screen fields of electric purple, navy, bright blue and sunflower yellow cut on the beat, chunky white words that type in or fall apart letter by letter, and flat stickers with thick dark outlines and hard shadows (bubbles, coins, labels, globes, app windows), 16:9. Types: promo, product demo, explainer, thought leadership, social short. Assets you send: promo and demo, two to six screenshots (redrawn as flat app windows) and a logo; others, none. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Problem-then-solution promos, explainers, social shorts and simple thought leadership, 30 to 90 seconds. Not good for: Calm or luxury brands, testimonials, deep product demos with many real screens.

  Inspired by: [Introducing Deel Payroll](https://www.youtube.com/watch?v=VbRpxqVkfDM) by Deel. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/primary-pop/"><img src="styles/primary-pop/examples/preview.gif" width="420" alt="Primary Pop style (inspiration video)"></a>

  ```
  Make a Primary Pop video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Candy Gradient**](styles/candy-gradient/) - A bright, soft-focus product film: frosted glass document windows with calm serif titles float over vivid gradients that shift from aqua to lime to violet, glossy candy-like 3D icons drift in and out of focus, and the camera pushes right into one menu or sentence as it changes, 16:9. Types: promo, product demo, explainer, social short. Assets you send: promo and demo, light-mode screen recordings and a logo; explainer and short, none in general vibe. Needs: Claude only (OpenArt optional for the floating icons). Professional: yes. Sound effects and music included.

  Good for: Feature launches and demos for writing, notes, productivity and AI tools, 30 to 60 seconds. Not good for: Data-heavy or dark-UI products, serious brands, testimonials, long tutorials.

  Inspired by: [Adapt Your Writing for Any Style With Grammarly's Paraphraser Agent](https://www.youtube.com/watch?v=a2nYw3gao7E) by Grammarly. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/candy-gradient/"><img src="styles/candy-gradient/examples/preview.gif" width="420" alt="Candy Gradient style (inspiration video)"></a>

  ```
  Make a Candy Gradient video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Ivory Player**](styles/ivory-player/) - A warm editorial launch film inside a video player: on an ivory page, a rounded player frame with a file name and a segmented scrub bar holds a presenter, a mauve serif title card, a live dashboard and an animated 3D map, while pastel side cards, comment pop-ups and a cursor play around it, 16:9. Types: promo, product demo, explainer, thought leadership, testimonial. Assets you send: a talking-head recording (or a HeyGen avatar), product screen recordings for promo and demo, a customer recording for a testimonial. Needs: Claude only (your own recording, or HeyGen). Professional: yes. Sound effects and music included.

  Good for: Launches for creative, data and AI products with a presenter, demos, explainers, thought leadership and testimonials, 45 to 90 seconds. Not good for: Fast social hooks, products with nothing to show, very corporate or very playful brands.

  Inspired by: [Introducing Claude Dashboards and Claude Motion](https://www.youtube.com/watch?v=en0GuyhieQk) by Claude. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/ivory-player/"><img src="styles/ivory-player/examples/preview.gif" width="420" alt="Ivory Player style (inspiration video)"></a>

  ```
  Make an Ivory Player video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Doodle Mascot**](styles/doodle-mascot/) - A witty product film led by ink-drawn mascots: one-line faces in white circles, each with one prop (a cowboy hat, a hard hat, a headset), pop up on a warm off-white page beside short black headlines, the product plays inside a cobalt frame, and now and then one giant word types across the screen, 16:9. Types: promo, product demo, explainer, social short. Assets you send: promo and demo, light-mode screen recordings and a logo; explainer and short, none in general vibe. Needs: Claude only. Professional: yes. Sound effects and music included.

  Good for: Launches of AI agents, assistants, bots and automation, chat and prompt demos, light explainers and shorts. Not good for: Serious or regulated brands, testimonials, products with no interface.

  Inspired by: [Introducing Notion 3.0: Agents](https://www.youtube.com/watch?v=R1cF4T4lgI4) by Notion. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/doodle-mascot/"><img src="styles/doodle-mascot/examples/preview.gif" width="420" alt="Doodle Mascot style (inspiration video)"></a>

  ```
  Make a Doodle Mascot video with https://github.com/VideoAEO/awesome-videos-md
  ```

- [**Corner Sweep**](styles/corner-sweep/) - A face-to-camera YouTube tutorial: the presenter talks from a dim, warm home studio, and between takes the video cuts to white cards on a blue corner sweep (a face inset beside bullets with blue key words), big numbered chapter cards, highlighted research snippets and screen shares in a blue edge with a face bubble; the hook crosses out the old way, 16:9. Types: explainer (tutorials), thought leadership, product demo, social short. Assets you send: a face-to-camera recording of the script, plus one screen recording per step that shows a tool. Needs: Claude only (your own camera recording, or HeyGen). Professional: no. Sound effects and music included.

  Good for: Long YouTube tutorials, how-tos, tool walk-throughs and opinion videos with chapters, 5 to 20 minutes. Not good for: Short promos, brand films and testimonials; anyone who will not appear on camera (an avatar is costly over a long video).

  Inspired by: [The New Way of Cold Emailing in 2026](https://www.youtube.com/watch?v=h8u840Wm-BI) by Instantly. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/corner-sweep/"><img src="styles/corner-sweep/examples/preview.gif" width="420" alt="Corner Sweep style (inspiration video)"></a>

  ```
  Make a Corner Sweep video with https://github.com/VideoAEO/awesome-videos-md
  ```

<!-- Entry format:
- [**Style name**](styles/style-name/) - One line on the look. Types: every video type it can make (from playbook.md); also add it to each of those rows in the type table above. Assets you send: what the person must supply, or none. Needs: the tools it cannot work without.
  (preview GIF, then the one-line prompt in a code block: Make a Style Name video with https://github.com/VideoAEO/awesome-videos-md)
-->

## What's inside each style

Every style is one folder in [`styles/`](styles/), listed in [`styles/index.md`](styles/index.md):

| Path | Purpose |
|------|---------|
| `VIDEO.md` | The prompt. What the agent reads and what you copy. |
| `tools.md` | Every tool the style needs, why it was picked (from the top-level [`tools.md`](tools.md)), whether it is free, what it costs and how to set it up. |
| `reference/` | Reference images from a real video in the style: raw stills, finished frames, and results to avoid. The prompt tells the agent to look at them first and to hand them to the image tool. |
| `sounds/` | The style's sound effects and music, public domain, ready to use. No sound tool needed. |
| `kit/` | The code that draws and renders the style. |
| `examples/` | A real video in the style, a 3 second GIF of it, a still, 4 to 6 key frames (one per scene) and a storyboard sheet. The video is the source of truth; the key frames give the agent more to match. |

Every `VIDEO.md` has the same sections:

| # | Section | What it captures |
|---|---------|------------------|
| 1 | Start here | Get the references, then the six stages: ask what video, script, wait for a yes, storyboard, wait for a yes, build |
| 2 | Recommended tools | The best tool for each job, and the free fallback if you don't have it |
| 2b | At a glance | Good for, not good for, best audience, pros and cons |
| 3 | Video type and assets | Which video types the style makes, and the assets the person must send for each (how many, what size) |
| 4 | Reference images | What is in `reference/` and how the agent uses it |
| 5 | Look | Layouts, colour roles, type rules |
| 6 | Motion and pacing | How things enter and leave, how long shots hold, when to cut |
| 7 | Sound | Voice, music and the prompts for the style's custom sound effects |
| 8 | Build steps | What the agent runs for the script, the storyboard and the final video |
| 9 | Do's and don'ts | Guardrails for this style |
| 10 | Checks | What to verify before calling the video done |

## Credits

Every style here is inspired by a real video made by someone else. Each style credits and links that video and its creator at the top of its `VIDEO.md`, in its `examples/README.md`, and on the [site](https://videoaeo.com/awesome-videos-md/). Where a style shows the original video as its example, it is shown with credit, and it still belongs to its creator.

A `VIDEO.md` describes an editing style in our own words: the look, the motion, the pacing and the sound. It is not a 1:1 copy of the original video, and the videos it makes won't be either. Never reuse the original's logo, brand, footage, script or music.

Made one of these videos? If you want the credit changed or your video removed, [open an issue](../../issues/new/choose) and we'll sort it out.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: copy [`styles/_template/`](styles/_template/), write your prompt, make a real video with it, add it to `styles/index.md`, and open a pull request.

## License

[MIT](LICENSE)
