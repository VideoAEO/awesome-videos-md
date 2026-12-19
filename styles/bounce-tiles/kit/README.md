# Kit

| File | What it is |
|------|------------|
| `engine/bt.html`, `engine/bt.js` | The three.js scene engine that drew the example in `../examples/`: rounded tiles whose glow is driven by their distance to the ball, bloom, depth blur, and a word overlay. Each move is picked by the URL hash (`#lift`, `#petals`, `#stairs`, `#wave`, `#orbit`, `#impact`, `#end`) and renders frame by frame through `window.render(t)` |
| `engine/cap.py` | `python3 cap.py <move> <outdir>` renders a move to 1280x720 PNG frames at 30 fps in headless Chrome (needs Playwright, and three.js installed with npm beside the page). Join them with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p move.mp4` |
| `tiles.py` | A simpler Python drawing kit for the signature move. `python3 tiles.py out/` renders a 3 second demo as PNG frames |

Swap the words, colours and timings in the arrays at the top of each move for your own video.
