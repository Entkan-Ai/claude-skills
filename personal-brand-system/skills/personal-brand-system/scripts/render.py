"""Render a local HTML page to PNG or PDF: render.py page.html out.png|out.pdf WIDTH HEIGHT
Serves the page's folder locally so fonts and images load. Needs: playwright and Chrome or Chromium."""
import functools, http.server, shutil, sys, threading
from pathlib import Path
from urllib.parse import quote
from playwright.sync_api import sync_playwright

page, out, W, H = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(page.parent)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
chrome = next((c for c in map(shutil.which, ("google-chrome", "chromium", "chromium-browser")) if c), None)
with sync_playwright() as p:
    b = p.chromium.launch(**({"executable_path": chrome} if chrome else {}))
    g = b.new_page(viewport={"width": W, "height": H})
    g.on("requestfailed", lambda r: print("Did not load:", r.url))
    g.on("response", lambda r: r.status >= 400 and print("Missing:", r.url))
    g.goto(f"http://127.0.0.1:{srv.server_port}/{quote(page.name)}", wait_until="load")
    g.evaluate("document.fonts.ready.then(() => true)"); g.wait_for_timeout(300)
    if out.lower().endswith(".pdf"): g.pdf(path=out, width=f"{W}px", height=f"{H}px", print_background=True)
    else: g.screenshot(path=out)
    b.close()
print("Wrote", out)
