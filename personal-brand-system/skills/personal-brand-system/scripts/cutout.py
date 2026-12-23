"""Cut people out of photos as transparent PNGs, hair included, and make a check sheet.
Needs: opencv-python-headless numpy onnxruntime pymatting. Downloads one model (about 180 MB) once."""
import argparse, urllib.request
from pathlib import Path
import cv2
import numpy as np
import onnxruntime as ort
from pymatting import estimate_alpha_cf, estimate_foreground_ml

URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx"
ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("photos", nargs="+")
ap.add_argument("--size", type=int, default=1400, help="longest side of the result")
ap.add_argument("--keep-dark", action="store_true", help="treat dark areas as the person; only for photos on a light background")
ap.add_argument("--sheet-color", default="DFAB8D")
a = ap.parse_args()

model = Path.home() / ".cache" / "personal-brand-system" / "isnet-general-use.onnx"
if not model.exists():
    model.parent.mkdir(parents=True, exist_ok=True); part = model.with_suffix(".part")
    print("Downloading the cutout model..."); urllib.request.urlretrieve(URL, part); part.rename(model)
net = ort.InferenceSession(str(model), providers=["CPUExecutionProvider"]); name = net.get_inputs()[0].name
out = Path(a.out); out.mkdir(parents=True, exist_ok=True); tiles = []
bg = np.array([int(a.sheet_color[i:i + 2], 16) for i in (4, 2, 0)], float)

for p in a.photos:
    im = cv2.imread(p)
    if im is None: print("Cannot read", p); continue
    im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB); q = min(1, a.size / max(im.shape[:2]))
    im = cv2.resize(im, None, fx=q, fy=q, interpolation=cv2.INTER_AREA); h, w = im.shape[:2]
    x = cv2.resize(im, (1024, 1024)).astype(np.float32); x = x / max(x.max(), 1) - .5
    m = net.run(None, {name: x.transpose(2, 0, 1)[None]})[0][0, 0]
    m = cv2.resize((m - m.min()) / max(float(np.ptp(m)), 1e-6), (w, h))
    if a.keep_dark: m = np.maximum(m, (cv2.GaussianBlur(im, (0, 0), 2).max(2) < 105).astype(np.float32))
    e = max(5, round(max(h, w) / 155)) | 1
    fg = cv2.erode((m > .9).astype(np.uint8), np.ones((e, e))); no = cv2.erode((m < .06).astype(np.uint8), np.ones((2 * e - 1,) * 2))
    if not fg.any(): print("No person found in", p); continue
    tri = np.full((h, w), .5); tri[fg > 0] = 1; tri[no > 0] = 0
    f = im / 255.; al = np.clip((estimate_alpha_cf(f, tri) - .06) / .88, 0, 1)
    o = (np.dstack([estimate_foreground_ml(f, al), al]) * 255 + .5).clip(0, 255).astype(np.uint8)
    dst = out / (Path(p).stem + ".png"); cv2.imwrite(str(dst), cv2.cvtColor(o, cv2.COLOR_RGBA2BGRA)); print(dst, o.shape[1], "x", o.shape[0])
    t = (o[..., 2::-1] * al[..., None] + bg * (1 - al[..., None])).astype(np.uint8); s = 500 / max(h, w)
    t = cv2.resize(t, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); c = np.full((500, 500, 3), 255, np.uint8); c[:t.shape[0], :t.shape[1]] = t; tiles.append(c)

if tiles:
    while len(tiles) % 3: tiles.append(np.full((500, 500, 3), 255, np.uint8))
    cv2.imwrite(str(out / "sheet.jpg"), np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]))
