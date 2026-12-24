# Kit

Every move is a Python file that draws one exact moment with `render(t)` at 1920x1080. Only the phone's body comes from Blender.

| File | What it is |
|------|------------|
| `lit.py` | Shared parts: easing, type as outlines, and `lit()`, which puts the moving pool of light, the rim and the rays behind any shape |
| `phone3d.py` | Models the made-up phone in Blender and renders its body without a screen |
| `ui.py` | The phone's screens, drawn as vectors: home screen, ask bar, answer cards |
| `cam.py` | Fits the drawn screen to the rendered phone, for the turn and for the close shots |
| `moves/ring.py` | The line of light that opens into a ring |
| `moves/beat.py` | Three backlit words, one after another |
| `moves/wall.py` | The feature wall, and one line growing into the headline |
| `moves/glide.py` | The phone rises, turns and the camera drops to the ask bar |
| `moves/answer.py` | Two questions and the cards that answer them |
| `moves/close.py` | The two-line stack, then the mark and name |
| `assemble.py` | Encodes a loop per move, then joins them all into one silent film |
| `fonts/` | Anton and Inter, with their Open Font License |

Render the phone once (about 20 to 30 minutes on four processor cores), then the moves, then join:

```
pip install bpy skia-python opencv-python-headless numpy
python3 phone3d.py turn phone/turn
python3 phone3d.py plate phone/plate
python3 moves/beat.py check 20,40,80          # a quick look at three frames
for m in ring beat wall glide answer close; do python3 moves/$m.py frames/$m; done
python3 assemble.py frames out
```

For a fast, grainy test of the phone, put `SPP=1` in front of the two `phone3d.py` lines. `glide` and `answer` need the phone; the other moves don't.
