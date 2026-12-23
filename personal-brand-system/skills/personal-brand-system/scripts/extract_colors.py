"""Real colours from an image: value, position, share, and contrast of every pair.
Needs: pillow numpy scikit-learn"""
import argparse, itertools, json
import numpy as np
from PIL import Image, ImageOps
from sklearn.cluster import KMeans

ap = argparse.ArgumentParser()
ap.add_argument("image"); ap.add_argument("--k", type=int, default=9)
ap.add_argument("--check", nargs="*", default=[], help="existing brand hex codes to look for")
ap.add_argument("--out", default="colors.json")
a = ap.parse_args()

im = ImageOps.exif_transpose(Image.open(a.image)).convert("RGBA")
W, H = im.size
s = im.copy(); s.thumbnail((240, 240)); w, h = s.size
px = np.asarray(s).reshape(-1, 4); solid = px[:, 3] > 200
rgb = px[solid, :3].astype(float); pos = np.argwhere(solid)[:, 0]

def lab(c):
    c = c / 255; c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92)
    x = c @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.9505, 1, 1.089]
    f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116)
    return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)

L = lab(rgb); k = min(a.k, len(np.unique(rgb, axis=0)))
km = KMeans(k, n_init=5, random_state=0).fit(L)
hexof = lambda c: "#%02X%02X%02X" % tuple(int(v) for v in c)
def where(i): return [round((pos[i] % w + .5) * W / w), round((pos[i] // w + .5) * H / h)]
cols = []
for j in range(k):
    m = np.where(km.labels_ == j)[0]
    i = m[np.linalg.norm(L[m] - km.cluster_centers_[j], axis=1).argmin()]
    cols.append({"hex": hexof(rgb[i]), "rgb": [int(v) for v in rgb[i]], "at_px": where(i), "share_percent": round(100 * len(m) / len(L), 1)})
cols.sort(key=lambda c: -c["share_percent"])

def lum(hx):
    v = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def contrast(p, q):
    x, y = sorted((lum(p), lum(q))); return round((y + .05) / (x + .05), 2)

checked = []
for hx in a.check:
    hx = "#" + hx.lstrip("#").upper(); t = np.array([[int(hx[i:i + 2], 16) for i in (1, 3, 5)]], float)
    d = np.linalg.norm(L - lab(t), axis=1); i = d.argmin()
    checked.append({"hex": hx, "nearest_pixel": hexof(rgb[i]), "distance": round(float(d[i]), 1), "at_px": where(i)})
names = [c["hex"] for c in (checked or cols)]
out = {"image_size": [W, H], "colors": cols, "checked": checked,
       "contrast": {f"{p} / {q}": contrast(p, q) for p, q in itertools.combinations(dict.fromkeys(names), 2)}}
json.dump(out, open(a.out, "w"), indent=1); print(json.dumps(out, indent=1))
