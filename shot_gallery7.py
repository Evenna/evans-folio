import glob, pathlib
from playwright.sync_api import sync_playwright
OUT = pathlib.Path('/root/evans-folio/ui_shots7'); OUT.mkdir(exist_ok=True)
exe = glob.glob('/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=['--no-sandbox','--font-render-hinting=none','--force-color-profile=srgb'])
    pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2)
    pg.goto('file:///root/evans-folio/src/evans-companion/static/mobile/gallery7.html', wait_until='load')
    pg.wait_for_timeout(1500)
    for i in range(1, 12):
        pg.locator(f'#s{i}').screenshot(path=str(OUT/f's{i:02d}.png'))
    b.close()
print('OK', len(list(OUT.glob('*.png'))))