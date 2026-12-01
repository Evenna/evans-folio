import asyncio, os
from playwright.async_api import async_playwright

SRC = "/root/evans-folio/src/evans-companion/static"
OUT = "/root/evans-folio/frames"
os.makedirs(OUT, exist_ok=True)

TARGETS = [
    ("mind-exhibit.html", "#mindViewport", "mind"),
    ("s02-recording.html", "#projectionScreen", "s02"),
    ("deep-night-chain.html", "#vector-shell", "night"),
    ("ai-architecture.html", ".stage", "arch"),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for f, sel, name in TARGETS:
            pg = await b.new_page(viewport={"width": 1700, "height": 1100}, device_scale_factor=3)
            await pg.goto("file://" + os.path.join(SRC, f), wait_until="load", timeout=25000)
            await pg.wait_for_timeout(3500)
            try:
                el = await pg.query_selector(sel)
                box = await el.bounding_box() if el else None
                print(name, "box", box)
                if el:
                    for i in (1, 2):
                        await pg.wait_for_timeout(2500)
                        await el.screenshot(path=f"{OUT}/{name}_{i}.png")
                else:
                    await pg.screenshot(path=f"{OUT}/{name}_full.png", full_page=True)
            except Exception as e:
                print("FAIL", name, e)
            await pg.close()
        await b.close()

asyncio.run(main())