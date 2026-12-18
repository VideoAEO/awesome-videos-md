"""Render kit/answer.html to transparent PNG frames with headless Chrome.

  python3 render_answer.py out_answer/ [seconds] [fps]
  (defaults: 2.0 s at 30 fps, 1920x1080)

Needs: pip install playwright, then either `python3 -m playwright install chromium` or an installed
Google Chrome (set CHROME=/path/to/chrome). Composite the frames over the stage, e.g. with
spectrum.py: python3 spectrum.py demo out/ 1920 1080 out_answer/"""
import os, sys, pathlib
from playwright.sync_api import sync_playwright

out = sys.argv[1] if len(sys.argv) > 1 else "out_answer"
secs = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
fps = int(sys.argv[3]) if len(sys.argv) > 3 else 30
os.makedirs(out, exist_ok=True)
html = pathlib.Path(__file__).with_name("answer.html").resolve().as_uri()
chrome = os.environ.get("CHROME") or next((p for p in ("/usr/bin/google-chrome", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome") if os.path.exists(p)), None)
with sync_playwright() as pw:
    try:
        b = pw.chromium.launch()
    except Exception:
        b = pw.chromium.launch(executable_path=chrome)
    pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto(html); pg.wait_for_timeout(300)
    for i in range(int(secs * fps)):
        pg.evaluate(f"setT({i / fps})")
        pg.screenshot(path=f"{out}/{i:04d}.png", omit_background=True)
    b.close()
print("wrote", int(secs * fps), "frames to", out)
