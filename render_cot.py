#!/usr/bin/env python3
"""Render high-quality screenshots from src/cot (the original 3D/CoT code)."""
import asyncio, os, shutil, subprocess, sys, time
from playwright.async_api import async_playwright

SRC = "/root/evans-folio/src/cot"
OUT = "/root/evans-folio/shots_cot"
PORT = 8811

PAGES = [
    ("chain",  "index.html",       4.5),
    ("s15",    "scene-s15.html",   5.0),
    ("s07",    "scene-s07.html",   5.0),
    ("s01",    "scene-s01.html",   5.0),
    ("s05",    "scene-s05.html",   5.0),
]

async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(PORT), "--bind", "127.0.0.1"],
                           cwd=SRC, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        async with async_playwright() as p:
            b = await p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader",
                                              "--enable-unsafe-swiftshader", "--no-sandbox"])
            for name, url, wait in PAGES:
                ctx = await b.new_context(viewport={"width": 1600, "height": 900},
                                          device_scale_factor=2)
                pg = await ctx.new_page()
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                try:
                    await pg.goto(f"http://127.0.0.1:{PORT}/{url}", wait_until="networkidle", timeout=45000)
                except Exception as e:
                    print(name, "GOTO-ERR", e)
                await pg.wait_for_timeout(int(wait * 1000))
                # nudges: move mouse so hover-driven states settle, then park it away
                await pg.mouse.move(800, 450)
                await pg.wait_for_timeout(400)
                await pg.mouse.move(1580, 20)
                await pg.wait_for_timeout(600)
                path = f"{OUT}/{name}.png"
                await pg.screenshot(path=path)
                print(name, "OK", os.path.getsize(path) // 1024, "KB", "errors:", errs[:2])
                await ctx.close()
            await b.close()
    finally:
        srv.terminate()

asyncio.run(main())