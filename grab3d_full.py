#!/usr/bin/env python3
"""Re-capture the 3D 'thinking chain' pages at useful moments.

The original grab3d.py shoots at t=2.5s / 4.5s / 6.5s. The page auto-plays a
6-step sequence (~5.4s+ per step, plus typing), so those three shots are all
from step 1-2 of 6, and the camera is still parked in a close-up on the
back-left node. This script additionally grabs:
  * t=3s    : first node close-up (same as before, sanity check)
  * t=14s   : mid sequence (3 nodes lit)
  * t=34s   : near end (5-6 nodes lit)
  * t=42s   : after the last step the camera animates home -> FULL 6-node
              overview, which is the frame you actually want for a hero image
It also prints the canvas bounding box, page errors, and the PNG byte size so
you can tell an empty/failed WebGL frame from a real one.

Usage: python3 grab3d_full.py
Out:   /root/evans-folio/frames3d_full/<page>_t<N>s.png
"""
import asyncio, os

from playwright.async_api import async_playwright

SRC = "/root/evans-folio/src/cot"
OUT = "/root/evans-folio/frames3d_full"
PAGES = ["index.html", "scene-s01.html", "scene-s03.html", "scene-s05.html"]
SHOTS = [(3000, "4s"), (14000, "14s"), (34000, "34s"), (42000, "42s")]

os.makedirs(OUT, exist_ok=True)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=["--force-color-profile=srgb"])
        for page_name in PAGES:
            path = os.path.join(SRC, page_name)
            pg = await b.new_page(viewport={"width": 1600, "height": 1000},
                                  device_scale_factor=2)
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)[:120]))
            try:
                await pg.goto("file://" + path, wait_until="load", timeout=25000)
            except Exception as e:
                print("LOADFAIL", page_name, e)
                await pg.close()
                continue
            name = page_name.replace(".html", "")
            canvas = await pg.query_selector("canvas.model-space")
            if not canvas:
                print("NOCANVAS", page_name)
                await pg.close()
                continue
            box = await canvas.bounding_box()
            print("BOX", name, box)
            elapsed = 0
            for at_ms, tag in SHOTS:
                await pg.wait_for_timeout(max(0, at_ms - elapsed))
                elapsed = at_ms
                fp = os.path.join(OUT, "%s_t%s.png" % (name, tag))
                # full stage, so DOM panels/labels that sit above the canvas
                # are included the way a viewer actually sees the page
                await pg.screenshot(path=fp, clip=box)
                print("OK", name, tag, os.path.getsize(fp), "bytes", "errs:", errs[:1])
            await pg.close()
        await b.close()


asyncio.run(main())