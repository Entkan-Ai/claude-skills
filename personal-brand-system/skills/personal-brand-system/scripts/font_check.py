"""List fonts in a folder (zips included): family, weight, scripts covered, licence notes.
Needs: fonttools brotli"""
import io, sys, zipfile
from pathlib import Path
from fontTools.ttLib import TTCollection, TTFont

SCRIPTS = {"Latin": "AZaz", "Digits": "09", "Arabic": "\u0634\u0627\u062f\u0648", "Cyrillic": "\u0416\u044f", "Greek": "\u03a9\u03c9", "Hebrew": "\u05d0\u05ea", "Devanagari": "\u0905\u0915"}
FONT = (".ttf", ".otf", ".woff", ".woff2", ".ttc")

def show(label, data):
    try:
        fs = TTCollection(io.BytesIO(data)).fonts if label.lower().endswith(".ttc") else [TTFont(io.BytesIO(data))]
    except Exception as e:
        print(f"UNREADABLE {label}: {e}"); return
    for f in fs:
        n = f["name"]; cmap = f.getBestCmap() or {}
        cover = [s for s, t in SCRIPTS.items() if all(ord(c) in cmap for c in t)]
        w = f["OS/2"].usWeightClass if "OS/2" in f else "?"
        if "fvar" in f:
            w = next((f"{int(x.minValue)}-{int(x.maxValue)}" for x in f["fvar"].axes if x.axisTag == "wght"), w)
        lic = (n.getDebugName(13) or n.getDebugName(14) or "not stated in the font").replace("\n", " ")[:140]
        print(f"{n.getDebugName(16) or n.getDebugName(1)} | {n.getDebugName(17) or n.getDebugName(2)} | weight {w} | {', '.join(cover)} | {lic}\n   {label}")

def item(label, data):
    low = label.lower()
    if "__macosx" in low: return
    if low.endswith(FONT): show(label, data)
    elif low.endswith((".txt", ".md")): print(f"NOTE {label}: {' '.join(data.decode('utf-8', 'replace').split())[:350]}")
    elif low.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for i in z.infolist():
                if not i.is_dir() and i.file_size < 60_000_000: item(f"{label}/{i.filename}", z.read(i))

root = Path(sys.argv[1])
for p in ([root] if root.is_file() else sorted(root.rglob("*"))):
    if p.is_file(): item(str(p), p.read_bytes())
