#!/usr/bin/env python3
"""Capture a sequence of frames so we can pick the best-composed one."""
import asyncio, os, subprocess, sys, time
from playwright.async_api import async_playwright

SRC = "/root/evans-folio/src/cot"
OUT = "/root/evans-folio/shots_cot/frames"
PORT = 8812
TARGETS = [("chain", "index.html"), ("s15", "scene-s15.html")]
TIMES = [2500, 5000, 7500, 10000, 12500, 15000, 18000]

async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=SRC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader",
                                              "--enable-unsafe-swiftshader", "--no-sandbox"])
            for name, url in TARGETS:
                ctx = await b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=2)
                pg = await ctx.new_page()
                await pg.goto(f"http://127.0.0.1:{PORT}/{url}", wait_until="networkidle", timeout=45000)
                t0 = time.time()
                for ms in TIMES:
                    await pg.wait_for_timeout(max(0, ms - int((time.time() - t0) * 1000)))
                    await pg.screenshot(path=f"{OUT}/{name}_{ms}.png")
                print(name, "done")
                await ctx.close()
            await b.close()
    finally:
        srv.terminate()

asyncio.run(main())