"""Dusk Lounge: render the style's graphic beats to PNG frames with headless Chrome.

Every graphic beat lives in dusk.html (frosted glass with a real backdrop blur over
gradient stages, teal icons, word-by-word captions, the 3D chapter stack).
This script opens it with Playwright, sets a beat up once, then steps time and
screenshots each frame. Captions and other overlays render with a transparent
background (alpha PNGs) to lay over the presenter or a stock clip in ffmpeg.

  pip install playwright && playwright install chromium     (or pass --chrome /path/to/chrome)

  python3 dusk.py demo out/                    # one still per beat at 1920x1080, for the storyboard
  python3 dusk.py beat stack 2.5 out/ --fps 30 # every frame of one beat (example params below)
  python3 dusk.py beat caption 3 out/ --alpha  # transparent caption frames for an overlay

Then for a full-frame beat:
  ffmpeg -framerate 30 -i out/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 beat.mp4
and for an overlay (alpha PNGs on top of a face shot):
  ffmpeg -i face.mp4 -framerate 30 -i out/%04d.png -filter_complex "[0][1]overlay=0:0:shortest=1" -c:v libx264 -crf 16 face_cap.mp4

In a real build, call render() from your own script with the beat's params taken
from the storyboard and the word timings of the voice (caption "at" list).
"""
import argparse
import pathlib
import sys

from playwright.sync_api import sync_playwright

KIT = pathlib.Path(__file__).resolve().parent
PAGE = (KIT / "dusk.html").as_uri()

# Example params for every beat. Generic words only: replace with your script's.
EXAMPLES = {
    "caption": {"words": "Most teams think their content already works", "key": 5,
                "at": [0, .25, .5, .8, 1.05, 1.35, 1.6]},
    "bigword": {"text": "Vague briefs", "side": "left"},
    "sidelabels": {"left": {"title": "Blog post", "lines": ["Read once", "Ranked by keyword"]},
                   "right": {"title": "Video", "lines": ["Watched twice", "Quoted by AI answers"]}},
    "icontile": {"icon": "clock", "label": "Every Monday"},
    "acronym": {"letters": ["C", "L", "E", "A", "R"],
                "words": ["Concise", "Labelled", "Evidence", "Action", "Review"], "step": 1.2},
    "versus": {"left": {"icon": "doc", "label": "A post is read"},
               "right": {"icon": "people", "label": "A video is remembered"}},
    "prompt": {"title": "Prompt 2", "text": "Every Monday at 9:00:\n- Read last week's top three posts\n- Pull one quote from each\n- Draft a 60 second script"},
    "iconlist": {"items": [{"icon": "target", "label": "Goal"}, {"icon": "doc", "label": "Proof"},
                           {"icon": "steps", "label": "Steps"}]},
    "ring": {"letters": ["P", "L", "A", "N"], "centre": "Loop"},
    "pillcard": {"pill": "One video", "card": "One clear question"},
    "network": {"nodes": ["Research", "Script", "Edit", "Review"], "title": "One brief, four helpers"},
    "stack": {"chapters": [{"icon": "spark", "title": "Why it matters now"}, {"icon": "doc", "title": "What to make first"},
                           {"icon": "gear", "title": "How to run it weekly"}, {"icon": "target", "title": "How to know it works"}],
              "active": 1},
    "strike": {"wrong": "Video = a bigger budget", "right": "for a better brief", "strikeAt": .9},
    "quote": {"lines": ["When writing becomes that cheap,", "attention becomes even more expensive."],
              "keys": ["cheap", "expensive"]},
}
# beats that sit on top of a face shot or stock clip (no stage of their own)
OVERLAYS = {"caption", "bigword", "sidelabels", "icontile", "quote"}


def render(page, beat, params, out_dir, length, fps=30, w=1920, h=1080, alpha=False, only=None):
    """Draw one beat. only=a time in seconds renders a single still instead of every frame."""
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    page.set_viewport_size({"width": w, "height": h})
    page.evaluate("([b, p, w, h]) => window.setup(b, p, w, h)", [beat, params, w, h])
    times = [only] if only is not None else [i / fps for i in range(int(round(length * fps)))]
    files = []
    for i, t in enumerate(times):
        page.evaluate("t => window.frame(t)", t)
        f = out / (f"{beat}.png" if only is not None else f"{i:04d}.png")
        page.screenshot(path=str(f), omit_background=alpha)
        files.append(f)
    return files


def open_page(p, chrome=None):
    browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
    page = browser.new_page()
    page.goto(PAGE)
    return browser, page


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["demo", "beat"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--size", default="1920x1080")
    ap.add_argument("--alpha", action="store_true")
    ap.add_argument("--bg", default="", help="presenter or stock frame behind an overlay beat (for stills)")
    ap.add_argument("--chrome", default=None)
    a = ap.parse_args()
    w, h = map(int, a.size.split("x"))
    with sync_playwright() as p:
        browser, page = open_page(p, a.chrome)
        if a.mode == "demo":
            out = a.args[0] if a.args else "demo"
            settle = {"iconlist": 2.4, "strike": 2.0, "acronym": 3.0, "network": 2.3, "prompt": 4.5, "stack": 1.6, "caption": 2.2, "ring": 1.4}
            for beat, params in EXAMPLES.items():
                params = dict(params)
                if beat in OVERLAYS and a.bg:
                    params["bg"] = pathlib.Path(a.bg).resolve().as_uri()
                render(page, beat, params, out, 0, w=w, h=h, alpha=beat in OVERLAYS and not a.bg,
                       only=settle.get(beat, 1.8))
                print("wrote", beat)
        else:
            beat, length, out = a.args[0], float(a.args[1]), a.args[2]
            params = dict(EXAMPLES[beat])
            if a.bg:
                params["bg"] = pathlib.Path(a.bg).resolve().as_uri()
            n = render(page, beat, params, out, length, fps=a.fps, w=w, h=h, alpha=a.alpha)
            print(f"wrote {len(n)} frames to {out}")
        browser.close()


if __name__ == "__main__":
    sys.exit(main())
