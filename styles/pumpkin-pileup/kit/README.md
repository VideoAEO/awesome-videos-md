# Kit

Each move is one HTML page. `render(t)` draws second `t` exactly, so every render comes out the same.

| File | What it is |
|------|------------|
| `pp.js` | The colours, rough outline, papers and Digby (`pose`, `act`, `digby`) |
| `climb.html`, `stacks.html`, `balloons.html`, `pileup.html`, `clock.html`, `slide.html`, `conduct.html`, `close.html` | One page per move, plus the ending. Words and timings are in the page |
| `cap.py` | Films one page: `python3 cap.py clock 3.6 out/clock` |
| `run.sh` | Films every page: `bash run.sh out` |
| `assemble.py` | Makes the loops and joins the moves with music: `python3 assemble.py out film ../sounds/music.mp3` |
| `fonts/` | Schibsted Grotesk, free on Google Fonts |

Lengths used in our example, in seconds: climb 6.4, stacks 3.8, balloons 4.2, pileup 5.3, clock 3.6, slide 3.6, conduct 6.6, close 3.4.
