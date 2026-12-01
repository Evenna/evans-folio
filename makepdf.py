import glob, os
from playwright.sync_api import sync_playwright

cands = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")
exe = cands[0] if cands else None
OUT = "/root/evans-folio/EVANS-folio-2026.pdf"

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
    pg.goto("file:///root/evans-folio/index.html", wait_until="load")
    pg.wait_for_timeout(2000)
    pg.emulate_media(media="print")
    pg.pdf(path=OUT, width="297mm", height="210mm", print_background=True,
           margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    b.close()
print("PDF:", OUT, os.path.getsize(OUT), "bytes")