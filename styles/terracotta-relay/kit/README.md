# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080). The chat that runs through `ask`, `relay` and `reply` is one list, `chat()` in `tr.js`, so the three scenes join with no jump.

| File | What it is |
|------|------------|
| `tr.js` | Shared parts: colours, easing, the squiggle and its draw on and off, serif lines word by word, the phone and its chat, the laptop, and the fonts |
| `line.html` | The scene line, word by word, with the hand-drawn underline |
| `ask.html` | The big terracotta bubble, the phone fading in round it and the pull back |
| `relay.html` | The phone steps aside, the laptop slides in, the squiggle works between them while three windows fill in turn |
| `reply.html` | The laptop slides out, the phone comes back to the middle, the answer streams in with its file card and tick |
| `open.html` | The two-line headline, its lift, and two line drawings joined by the squiggle |
| `close.html` | The loop mark, the name letter by letter and the web address |
| `cap.py` | Renders a move to JPEG frames |
| `sheet.py` | Puts a few frames side by side, for checking |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `fonts/` | Source Serif 4 and DM Sans, with their Open Font Licenses |

Render and join:

```
python3 cap.py relay 6.4 check 30,90,150        # a quick look at three frames
for m in "line 3.4" "ask 3.6" "relay 6.4" "reply 4.2" "open 4.6" "close 3.2"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
