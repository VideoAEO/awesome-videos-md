# Kit

| File | What it is |
|------|------------|
| `draw.py` | Draws one finished frame from a still and its words: the grey or black page, the graph grid or light streaks, the vignette, the cut-out with its push-in, the corner band, the script and bold lines, the red key phrase (highlighter or glow), the red and teal edge split and the grain. Pass `--t` from 0 to 1 to move through a shot. Adapt it for the full render |
| `fonts/` | Great Vibes and Poppins (Bold, Medium), SIL Open Font License |
| `inspiration.mp4` | The inspiration video this style was drawn from, kept beside the code so the build can be compared with it frame by frame. Copy its look, never its creator, person, words, footage or sounds |

Example:

```
python3 draw.py my-still.png out.jpg --page dark \
  --script "It rebuilds them" --bold "every single time" --key "every single time" --keystyle glow
```
