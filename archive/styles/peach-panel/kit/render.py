"""Render a Peach Panel video (picture only) from a shot list.

    python3 render.py demo.json out/                 # placeholder face
    python3 render.py shots.json out/ --face face.mp4 # your HeyGen render (same length as the voice)
    python3 render.py demo.json out/ --stills         # one still per scene, for the storyboard
    python3 render.py demo.json out/ --only 2,7 --size 1080x1920   # quick check of two scenes in 9:16

Every graphic is drawn by peach.html in headless Chrome, one frame at a time.
Board scenes draw the face card's white border and shadow; ffmpeg lays the face inside it.
Overlay scenes are transparent over the full-frame face. Section cards have no face.
Writes out/video.mp4 (no sound) and out/cues.json (sound cues for mix.py).

Needs: pip install playwright pillow numpy; npx playwright install chromium (or pass --chrome PATH); ffmpeg.
"""
import argparse, json, os, subprocess, shutil, sys
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))

def sh(*a):
    subprocess.run(a, check=True)

def placeholder_face(path, W, H):
    """A stand-in for the HeyGen face: a dim, warm room with a soft silhouette. Replace with --face."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.zeros((H, W, 3), np.float32)
    base[:] = (52, 46, 52)
    glow = np.exp(-(((x - W * .78) / (W * .25)) ** 2 + ((y - H * .25) / (H * .3)) ** 2))
    base += glow[..., None] * np.array([70, 50, 25])
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    cx = W * .5
    d.ellipse([cx - H * .11, H * .18, cx + H * .11, H * .46], fill=(28, 24, 26))
    d.rounded_rectangle([cx - H * .3, H * .5, cx + H * .3, H * 1.1], radius=int(H * .2), fill=(24, 21, 23))
    d.ellipse([W * .08, H * .45, W * .22, H * .75], fill=(46, 70, 44))  # a plant
    im = im.filter(ImageFilter.GaussianBlur(H / 160))
    d = ImageDraw.Draw(im)
    d.text((24, H - 40), "FACE (your HeyGen render goes here)", fill=(150, 140, 140))
    im.save(path)

def mask(path, w, h, shape):
    m = Image.new("L", (w * 4, h * 4), 0)
    d = ImageDraw.Draw(m)
    if shape == "circle":
        d.ellipse([0, 0, w * 4 - 1, h * 4 - 1], fill=255)
    else:
        d.rounded_rectangle([0, 0, w * 4 - 1, h * 4 - 1], radius=34 * 4 * w // 480, fill=255)
    m.resize((w, h), Image.LANCZOS).save(path)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--face"); ap.add_argument("--chrome", default=shutil.which("google-chrome"))
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--only", help="comma-separated scene numbers, for quick checks")
    ap.add_argument("--size", help="override the size, e.g. 1080x1920")
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    if a.size: spec["size"] = [int(v) for v in a.size.split("x")]
    if a.only: spec["scenes"] = [spec["scenes"][int(k)] for k in a.only.split(",")]
    W, H = spec["size"]; fps = spec.get("fps", 30)
    os.makedirs(a.out, exist_ok=True)
    face = a.face
    if not face:
        face = os.path.join(a.out, "face-placeholder.png")
        placeholder_face(face, W, H)

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=a.chrome) if a.chrome else p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + os.path.join(HERE, "peach.html"))
        pg.evaluate("s=>window.load(s)", spec)
        pg.evaluate("document.fonts.ready")
        t0, allcues, parts = 0.0, [], []
        for i, sc in enumerate(spec["scenes"]):
            info = pg.evaluate("i=>window.info(i)", i)
            for c in pg.evaluate("i=>window.cues(i)", i):
                allcues.append({"t": round(t0 + c["t"], 3), "sound": c["sound"], "scene": i})
            d = os.path.join(a.out, f"s{i:02d}"); os.makedirs(d, exist_ok=True)
            n = int(round(sc["dur"] * fps))
            frames = [int(n * .8)] if a.stills else range(n)
            for f in frames:
                pg.evaluate("([i,t])=>window.draw(i,t)", [i, f / fps])
                pg.screenshot(path=os.path.join(d, f"{f:05d}.png"), omit_background=True)
            if a.stills:
                t0 += sc["dur"]; continue
            # composite: face (full frame, or in the card) under the drawn frames
            seg = os.path.join(a.out, f"s{i:02d}.mp4")
            src = sc.get("plate") or face   # "plate": a still of the empty room, for overlays without a face
            if sc.get("plate"): src = os.path.join(os.path.dirname(os.path.abspath(a.spec)), src)
            img = src.lower().endswith((".png", ".jpg", ".jpeg"))
            fin = (["-loop", "1", "-framerate", str(fps), "-t", str(sc["dur"]), "-i", src] if img
                   else ["-ss", f"{t0:.3f}", "-t", str(sc["dur"]), "-i", src])
            frm = ["-framerate", str(fps), "-i", os.path.join(d, "%05d.png")]
            cover = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
            if sc["type"] == "section":
                fc = "[0:v]format=yuv420p[v]"; ins = frm
            elif info["card"] is None:  # overlay over the full-frame face
                fc = f"[0:v]{cover},fps={fps},setsar=1[f];[f][1:v]overlay=0:0:format=auto,format=yuv420p[v]"; ins = fin + frm
            else:
                c = info["card"]; cw, ch, cx, cy = int(c["w"]), int(c["h"]), int(c["x"]), int(c["y"])
                mp = os.path.join(a.out, f"mask{i:02d}.png"); mask(mp, cw, ch, c["shape"])
                # the face card shows head and shoulders: crop the middle of the full frame, then fit the card
                fc = (f"color=black:s={W}x{H}:r={fps}:d={sc['dur']}[bg];"
                      f"[0:v]{cover},crop=iw*0.5:ih*0.92:iw*0.25:0,scale={cw}:{ch}:force_original_aspect_ratio=increase,crop={cw}:{ch},fps={fps}[fc];"
                      f"[2:v]format=gray[m];[fc][m]alphamerge[fa];[bg][1:v]overlay=0:0:format=auto[b1];[b1][fa]overlay={cx}:{cy}:format=auto,format=yuv420p[v]")
                ins = fin + frm + ["-loop", "1", "-i", mp]
            sh("ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[v]",
               "-t", str(sc["dur"]), "-r", str(fps), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", seg)
            parts.append(seg); t0 += sc["dur"]
        b.close()

    json.dump(allcues, open(os.path.join(a.out, "cues.json"), "w"), indent=1)
    if a.stills:
        print("stills in", a.out); return
    lst = os.path.join(a.out, "parts.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    sh("ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(a.out, "video.mp4"))
    print("wrote", os.path.join(a.out, "video.mp4"), f"{t0:.1f} s,", len(allcues), "sound cues")

if __name__ == "__main__":
    main()
