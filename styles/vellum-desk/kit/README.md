# Kit

Every move is a web page that draws one exact moment with `render(t)`, at 1280x720 (rendered at 1920x1080).

| File | What it is |
|------|------------|
| `vd.js` | Shared parts: easing, the slow camera drift, typing with bold words, the shimmer band, serif word reveals, icons, the cursor, cards and chips, and the fonts |
| `ask.html` | The request card: the sentence types in with its key words bold, a file thumbnail, the cursor glides to the button and presses it |
| `status.html` | The status line shimmers twice, then shrinks to a small heading in the top left as the first task row arrives |
| `jobs.html` | Four task rows with shimmering teal labels, helper chips in a right column that glow while busy, then ticks |
| `connect.html` | A calendar card with a week strip and a switch the cursor flips; the card blurs away and two toasts rise |
| `answer.html` | The serif answer word by word, three option cards, the chosen one glows and its pill turns from "Booking" to "Booked" |
| `verbs.html` | A big serif past-tense word that swaps every 1.5 s beside a column of app screens flowing down |
| `close.html` | The closing serif line; its full stop grows into a round mark with the name under it |
| `cap.py` | Renders a move to JPEG frames |
| `assemble.py` | Encodes a loop per move, then joins them all with the music and effects |
| `fonts/` | Geist and Newsreader, with their Open Font Licenses |

Render and join:

```
python3 cap.py ask 5 check 30,90,130        # a quick look at three frames
for m in "ask 5" "status 2.8" "jobs 3.6" "connect 4" "answer 4.3" "verbs 6" "close 3.4"; do set -- $m; python3 cap.py $1 $2 frames/$1; done
python3 assemble.py "$PWD/frames" ../sounds out
```

`cap.py` uses Chrome at `/usr/bin/google-chrome` if it is there, otherwise Playwright's own Chromium.
