import asyncio, os
from playwright.async_api import async_playwright

SRC = "/root/evans-folio/src/cot"
OUT = "/root/evans-folio/frames3d"
os.makedirs(OUT, exist_ok=True)
PAGES = ["index.html", "scene-s01.html", "scene-s02.html", "scene-s03.html", "scene-s04.html", "scene-s05.html"]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--force-color-profile=srgb"])
        for d in PAGES:
            path = os.path.join(SRC, d)
            pg = await b.new_page(viewport={"width": 1600, "height": 1000}, device_scale_factor=2)
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:90]))
            try:
                await pg.goto("file://" + path, wait_until="load", timeout=25000)
            except Exception as e:
                print("LOADFAIL", d, e); await pg.close(); continue
            name = d.replace(".html", "")
            try:
                el = await pg.query_selector("canvas.model-space")
                if not el:
                    print("NOCANVAS", d); await pg.close(); continue
                box = await el.bounding_box()
                print("BOX", name, box)
                for i, t in enumerate([2500, 4500, 7000]):
                    await pg.wait_for_timeout(t if i == 0 else 2000)
                    await el.screenshot(path=f"{OUT}/{name}_{i+1}.png")
                print("OK", name, "errs:", errs[:2])
            except Exception as e:
                print("SHOTFAIL", d, e)
            await pg.close()
        await b.close()

asyncio.run(main())