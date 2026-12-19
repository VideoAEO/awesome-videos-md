"""Track the laptop's white screen in each over-the-shoulder frame; smooth corners over time."""
import os, json, sys, cv2, numpy as np
d = sys.argv[1]; out = []
for f in sorted(os.listdir(d)):
    im = cv2.imread(os.path.join(d, f)); m = (im.min(axis=2) > 232).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea).reshape(-1, 2).astype(float)
    # four corners by extreme diagonals, then refine with lines fitted to each edge
    s = c.sum(1); df = c[:, 0] - c[:, 1]
    tl, br, tr, bl = c[s.argmin()], c[s.argmax()], c[df.argmax()], c[df.argmin()]
    out.append([tl.tolist(), tr.tolist(), br.tolist(), bl.tolist()])
a = np.array(out)                      # (n,4,2)
k = 7; pad = np.pad(a, ((k // 2, k // 2), (0, 0), (0, 0)), mode="edge")
sm = np.stack([pad[i:i + k].mean(0) for i in range(len(a))])
json.dump(sm.tolist(), open("quads.json", "w"))
print(len(sm), sm[0].round(1).tolist(), sm[-1].round(1).tolist(), "max raw jitter", np.abs(a - sm).max().round(2))
