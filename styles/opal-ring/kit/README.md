# Kit

Every move is a web page that draws one exact moment with `render(t)` on a 1280x720 stage, filmed at 1.5x to 1920x1080.

| File | What it is |
|------|------------|
| `or.js` | Shared parts: the palette, easing, the opal glow, rings with running dots, hairlines, dot grids, blur in and out, typing, the frosted glass, pill and mono styles, the mark and the fine grain |
| `name.html` | One ring settles and becomes the O of the name; the other letters slide in; dots run round the bowls |
| `sources.html` | A wide gradient panel; "+ Name" pills pop in on a diagonal; a white dot grid fills beside it |
| `prompt.html` | A ring stretches into a long glass capsule, the rule types along it, the send dot fills with light, and it draws back into a ring |
| `draft.html` | A message bubble, three answer rings, the chosen one fills with opal light, and a reply bubble types |
| `metrics.html` | One word and three glass columns that fill with light while their numbers count |
| `cycle.html` | A blue line swoops in, draws a loop through four stops and swells into the white ring |
| `close.html` | The end card: the mark, the name and the web address |
| `cap.py` | Renders a move to JPEG frames at 30 fps |
| `assemble.py` | Joins the moves with a soft blur dissolve and lays the music and the effects (cue list at the top) |
| `fonts/` | Outfit and DM Mono, with their Open Font Licenses |

Render and join:

```
python3 cap.py name 4.0 check 30,90               # a quick look at two frames
for m in "name 4.0" "sources 3.4" "prompt 4.0" "draft 4.4" "metrics 3.6" "cycle 4.6" "close 2.8"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out.mp4
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
