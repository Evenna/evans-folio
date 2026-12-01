#!/usr/bin/env python3
"""Objective pixel stats for print feasibility on a #060606 dark page.

Usage:  python3 inspect_imgs.py [img ...]
Prints size + luminance distribution so "too dark / too grey / too noisy"
can be judged by numbers instead of eyeballing.
"""
import sys, os

try:
    from PIL import Image
    import numpy as np
except ImportError as e:  # pragma: no cover
    sys.exit("need Pillow + numpy: pip install pillow numpy  (%s)" % e)

DEFAULT = [
    "/tmp/cards.png",
    "/tmp/scenes.png",
    "/root/evans-folio/frames3d/index_3.png",
    "/root/evans-folio/frames3d/scene-s01_3.png",
    "/root/evans-folio/frames3d/scene-s03_3.png",
    "/root/evans-folio/frames3d/scene-s05_3.png",
]

def pct(a, q):
    return float(np.percentile(a, q))

def report(path):
    if not os.path.exists(path):
        print("MISSING", path)
        return
    im = Image.open(path)
    w, h = im.size
    kb = os.path.getsize(path) / 1024.0
    luma = np.asarray(im.convert("L"), dtype=np.float32)
    # ignore a 1px border, screenshots sometimes have a hairline
    core = luma[1:-1, 1:-1] if min(luma.shape) > 4 else luma
    print("=" * 74)
    print("%s  %dx%d  %.0f KB  %.2f MB raw  ar=%.3f" % (
        os.path.basename(path), w, h, kb, w * h * 3 / 1e6, w / h))
    print("  luma mean %.1f  median %.1f  p90 %.0f  p99 %.0f  p99.9 %.0f  max %.0f" % (
        core.mean(), pct(core, 50), pct(core, 90), pct(core, 99), pct(core, 99.9), core.max()))
    for t in (16, 32, 64, 128, 200):
        print("  %% pixels > %3d : %5.2f%%" % (t, 100.0 * (core > t).mean()))
    # how much of the frame is essentially paper-black?
    print("  %% pixels <= 10 (dead black) : %5.2f%%" % (100.0 * (core <= 10).mean()))
    # 300dpi print size, A4 landscape = 297 x 210 mm
    print("  -> at 300dpi prints %.0f x %.0f mm (A4 landscape 297x210)" % (
        w / 300 * 25.4, h / 300 * 25.4))
    print("  -> at 200dpi prints %.0f x %.0f mm" % (w / 200 * 25.4, h / 200 * 25.4))

if __name__ == "__main__":
    for p in (sys.argv[1:] or DEFAULT):
        report(p)