import asyncio, os, glob
from playwright.async_api import async_playwright

SRC = "/root/evans-folio/src/evans-companion/static"
OUT = "/root/evans-folio/frames"
os.makedirs(OUT, exist_ok=True)
DEMOS = ["mind-exhibit.html", "deep-night-chain.html", "s02-recording.html", "ai-architecture.html", "index.html"]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--force-color-profile=srgb"])
        for d in DEMOS:
            path = os.path.join(SRC, d)
            if not os.path.exists(path):
                print("MISS", d); continue
            pg = await b.new_page(viewport={"width": 1600, "height": 1000}, device_scale_factor=2)
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:80]))
            try:
                await pg.goto("file://" + path, wait_until="load", timeout=20000)
            except Exception as e:
                print("LOADFAIL", d, e); await pg.close(); continue
            name = d.replace(".html", "")
            for i, wait in enumerate([1200, 4000, 7000]):
                await pg.wait_for_timeout(wait if i == 0 else wait - 1200)
                await pg.screenshot(path=f"{OUT}/{name}_{i+1}.png")
            print("OK", name, "errs:", errs[:2])
            await pg.close()
        await b.close()

asyncio.run(main())