import glob, sys
from playwright.sync_api import sync_playwright

idx = int(sys.argv[1]) if len(sys.argv) > 1 else 5
out = sys.argv[2] if len(sys.argv) > 2 else f"/root/evans-folio/pv2/p{idx}.png"
exe = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")[0]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
    pg.goto("file:///root/evans-folio/index.html", wait_until="load")
    pg.wait_for_timeout(2500)
    el = pg.locator("section.page").nth(idx - 1)
    el.screenshot(path=out)
    b.close()
print("OK", out)