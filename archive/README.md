# Archived styles

These 8 face-led YouTube styles ("talking head") are archived for now (19 Dec 2026). They are not listed in the README, the style index or on the site, and the one-line prompt won't find them. Nothing was deleted: each folder is here as it was.

## Restore a style

1. Move its folder back: `git mv archive/styles/<style> styles/<style>`
2. Put its row (below) back into `styles/index.md` and its entry (below) back into `README.md` under "All styles", and add its name to the matching rows of the type table.
3. Update the style count in the README badge and status line.
4. Put its card back on the styles page (see `archive/awesome-videos-md/` in the videoaeo-site repo).

## Rows for styles/index.md

| Style | Folder | Use for | Best audience | Types | Required assets | Images | Sound | Professional | Status | One-line prompt |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Constellation Studio | [constellation-studio/](styles/constellation-studio/VIDEO.md) | Face-led long explainers that make an invisible system concrete: a presenter in a dark studio, then a near-black stage with a violet corner glow, a glowing sphere with a star mesh, brackets to label chips, grids of violet squares, numbered panels and tip cards, in numbered chapters, 16:9. Face amount is your choice (Light about 20% to All) | Creators, marketers and founders on YouTube who like a sleek, techy, late-night look | Explainer, thought leadership, social short | None (logo optional). Presenter face via HeyGen | None, drawn in code (`kit/constellation.py`) | Included (public domain) | No | Ready. Example is a 45 s reel of the inspiration video, plus 15 reference frames from across the full video and a working drawing kit; no video made with the prompt yet | `Make a Constellation Studio video with https://github.com/VideoAEO/awesome-videos-md` |
| Callout Walkthrough | [callout-walkthrough/](styles/callout-walkthrough/VIDEO.md) | Long software tutorials led by a presenter: screen recordings on a dark stage with dim-and-box yellow callouts and typing captions, example pills, a face card, wedge-wipe chapter openers, dark mono title cards, a split-screen hook with ticks and crosses, 16:9 | People learning a tool: knowledge workers, marketers, operators and small-business owners | Product demo, explainer, promo | Demo: a screen recording of every step (1920x1080+). Promo: 2 to 4 feature recordings and a logo. Explainer: none in general vibe. Presenter face via HeyGen, Light, Medium or Heavy | None, drawn in code (kit/callout.py) around your recordings | Included (public domain) | No | Ready. Example is a 44 s reel of the inspiration video, plus a 14 s code-only kit demo; no video made with the prompt yet | `Make a Callout Walkthrough video with https://github.com/VideoAEO/awesome-videos-md` |
| Peach Panel | [peach-panel/](styles/peach-panel/VIDEO.md) | Calm, trustworthy, face-led explainers that compare options and walk through numbers: a presenter in a cosy dim room with bold white lists, ticks and bars beside them, cut with light grey boards (line drawings that fill with colour, arrow diagrams, charts, a big price over a table filling in, peach panels of dark pills) with the presenter in a rounded card, 16:9 (also 9:16, 4:5) | Adults weighing a decision: consumers, small-business owners, professionals (money, legal, health, career) | Explainer, thought leadership, social short | None (the real figures for any table, with sources). Presenter face via HeyGen: light, medium or heavy face plan | Optional (OpenArt for cut-outs and a room plate) | Included (public domain) | No | Ready. Working kit for all 16 building blocks; example is a 44 s reel of the inspiration video, 18 reference frames from the whole source | `Make a Peach Panel video with https://github.com/VideoAEO/awesome-videos-md` |
| Studio Screencast | [studio-screencast/](styles/studio-screencast/VIDEO.md) | Long-form software tutorials where the raw screen carries the video: a presenter in a dark, warm studio with a big product wordmark, a quick preview of the results on a grey mat, then minute-long full-bleed light-mode recordings with only a yellow cursor spot, file windows swinging in from the right in 3D, short full-frame face spots, a follow strip at the end. No callouts, captions or cards, 16:9 | Office workers, small-business owners and team leads who want to watch a tool do a real job and copy it | Product demo, explainer, promo | Demo: a screen recording of every step (1920x1080+, light mode), the logo and a screenshot of each file named. Promo: 4 to 6 result clips plus step recordings. Explainer: none in general vibe. Presenter face via HeyGen (light about 15%, medium, heavy or none) | None | Included (public domain) | No | Ready. Example is a 47 s reel of the inspiration video covering every move; kit has working code; no video made with the prompt yet | `Make a Studio Screencast video with https://github.com/VideoAEO/awesome-videos-md` |
| Dusk Lounge | [dusk-lounge/](styles/dusk-lounge/VIDEO.md) | Long, face-led documentary explainers: a seated interview in a warm living room with violet light behind, two camera angles, about half the video on the face (you pick light, medium or heavy), cut with frosted-glass beats on violet, cyan and teal gradients, a frosted 3D chapter stack, word-by-word key-line captions and warm stock clips, 16:9 | Professionals and leaders: executives, managers, consultants, educators, founders who write. Documentary taste | Thought leadership, explainer, promo, testimonial | A HeyGen twin or your own footage. Promo: a logo and 2 to 4 screenshots. Testimonial: real filmed interview footage of the customer | HeyGen for the face; OpenArt optional for rare 3D illustrations; every graphic beat ready in code (`kit/`) | Included (public domain) | No | Ready. Example is a 44 s reel of the inspiration video; 17 reference frames from the whole video; working kit; no video made with the prompt yet | `Make a Dusk Lounge video with https://github.com/VideoAEO/awesome-videos-md` |
| Sage Flowchart | [sage-flowchart/](styles/sage-flowchart/VIDEO.md) | Calm, face-led technical explainers of how a system or feature works: a presenter in a warm sunlit room (light, medium or heavy face plan), off-white pages where sage flowcharts build node by node, terminal and code cards stacking on a sage background with faint wavy lines, serif section titles, terracotta bar charts beside the presenter, 16:9 | Developers, technical buyers and thoughtful professionals. Calm, editorial, design-led taste | Explainer, product demo, thought leadership, promo | None. Demo and promo: the real commands, settings or screens shown, and any figures with sources. Presenter face via HeyGen | None, drawn in code (working kit included) | Included (public domain) | Yes | Ready. Example is a 44 s reel of the inspiration video; kit has a 14 s demo; no video made with the prompt yet | `Make a Sage Flowchart video with https://github.com/VideoAEO/awesome-videos-md` |
| Wallpaper Split | [wallpaper-split/](styles/wallpaper-split/VIDEO.md) | Bright creator tutorials that look like a desktop: a vivid gradient wallpaper framing a white card where black line icons pop in and become a title beside the presenter in a tall frame, then full white slides (tables with ticks, branching lines, wireframes) and screen recordings with the presenter in a corner card; face-led, with a choice of how much HeyGen face, 16:9 | Tech-curious creators, founders and solo builders on YouTube. Bright, modern taste | Explainer, product demo, thought leadership | Demo: a screen recording of every step (1920x1080+). Explainer and thought leadership: none in general vibe. Presenter face via HeyGen, amount picked by you (Light about 10% to Full) | None (wallpaper, slides and words all drawn in code with kit/wallsplit.py) | Included (public domain) | No | Ready. Example is a 40 s reel of the inspiration video, plus 15 frames from across the full 17 min; working drawing kit; no video made with the prompt yet | `Make a Wallpaper Split video with https://github.com/VideoAEO/awesome-videos-md` |
| Corner Sweep | [corner-sweep/](styles/corner-sweep/VIDEO.md) | Long face-to-camera YouTube tutorials: a presenter in a dim warm studio, white cards on a blue corner sweep with a face inset and blue key words, numbered chapter cards, highlighted snippets, screen shares with a face bubble, 16:9 | YouTube learners: marketers, founders, freelancers, sales and creator audiences | Explainer, thought leadership, product demo, social short | A face-to-camera recording of the whole script (1080p+); one screen recording (1920x1080+) per step that shows a tool; sources for statistics | None, drawn in code around your recordings | Included (public domain) | No | Ready. Example is the inspiration video; no video made with the prompt yet | `Make a Corner Sweep video with https://github.com/VideoAEO/awesome-videos-md` |

## Entries for README.md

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

- [**Corner Sweep**](styles/corner-sweep/) - A face-to-camera YouTube tutorial: the presenter talks from a dim, warm home studio, and between takes the video cuts to white cards on a blue corner sweep (a face inset beside bullets with blue key words), big numbered chapter cards, highlighted research snippets and screen shares in a blue edge with a face bubble; the hook crosses out the old way, 16:9. Types: explainer (tutorials), thought leadership, product demo, social short. Assets you send: a face-to-camera recording of the script, plus one screen recording per step that shows a tool. Needs: Claude only (your own camera recording, or HeyGen). Professional: no. Sound effects and music included.

  Good for: Long YouTube tutorials, how-tos, tool walk-throughs and opinion videos with chapters, 5 to 20 minutes. Not good for: Short promos, brand films and testimonials; anyone who will not appear on camera (an avatar is costly over a long video).

  Inspired by: [The New Way of Cold Emailing in 2026](https://www.youtube.com/watch?v=h8u840Wm-BI) by Instantly. Not a 1:1 copy: the prompt describes the style in its own words.



  <a href="styles/corner-sweep/"><img src="styles/corner-sweep/examples/preview.gif" width="420" alt="Corner Sweep style (inspiration video)"></a>

  ```
  Make a Corner Sweep video with https://github.com/VideoAEO/awesome-videos-md
  ```

<!-- Entry format:
