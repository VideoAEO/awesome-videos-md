# Kit

| File | What it is |
|------|------------|
| `sweep.py` | Python drawing kit: the blue corner sweep (`sweep_bg()`), bullet cards with a rounded face inset and blue key words (`bullet_card()`, mark key words with `*stars*`), big numbered chapter cards (`section_card()`), the "LATER IN THE VIDEO" pill (`pill()`). `python3 sweep.py out/` renders a 3 second demo (a chapter card slides in, then a bullet card lands line by line). Join with `ffmpeg -framerate 30 -i out/%04d.png -pix_fmt yuv420p demo.mp4` |
