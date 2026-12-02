import glob, pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/root/evans-folio/ui_shots'); OUT.mkdir(exist_ok=True)
exe = glob.glob('/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=['--no-sandbox','--font-render-hinting=none'])
    pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=3)
    pg.goto('file:///root/evans-folio/src/evans-companion/static/mobile/gallery.html', wait_until='load')
    pg.wait_for_timeout(1200)
    for i in range(1, 12):
        el = pg.locator(f'#s{i}')
        el.screenshot(path=str(OUT/f's{i:02d}.png'))
    b.close()
print('OK', len(list(OUT.glob('*.png'))))
