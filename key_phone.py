#!/usr/bin/env python3
"""Crop a generated iPhone mockup out of its flat background, key it to alpha,
normalise to the exact iPhone device ratio, and (optionally) render a paper preview.

usage: python3 key_phone.py gen/en_v1_1.png [out_basename] [--ratio 2.174] [--prev]
"""
import sys
from PIL import Image, ImageFilter
import numpy as np

RATIO = 2.174
MAX_STRETCH = 0.02  # overridable with --max-stretch (percent), e.g. --max-stretch 3


def cut(src, dst, ratio=RATIO):
    im = Image.open(src).convert('RGB')
    a = np.array(im).astype(np.float32)
    bg = a[2, 2].copy()
    d = np.abs(a - bg).sum(2)
    # robust bbox: a row/col only counts as device if a real share of it differs
    # (the flat canvas carries a faint gradient that fools a plain min/max bbox)
    strong = d > 40
    # the device fills ~94% of the canvas height and ~66% of its width, so a real
    # device column/row differs along most of that span; a looser threshold lets
    # the canvas glow inflate the box and squashes the 2.13 device ratio
    cols = np.where(strong.sum(0) > strong.shape[0] * 0.45)[0]
    rows = np.where(strong.sum(1) > strong.shape[1] * 0.35)[0]
    if len(cols) == 0 or len(rows) == 0:
        m = d > 18
        ys, xs = np.where(m)
        x0, x1, y0, y1 = int(xs.min()), int(xs.max()), int(ys.min()), int(ys.max())
    else:
        x0, x1, y0, y1 = int(cols[0]), int(cols[-1]), int(rows[0]), int(rows[-1])
    # tighten to the alpha we will actually keep
    m = d > 18
    sub = m[y0:y1 + 1, x0:x1 + 1]
    ys, xs = np.where(sub)
    x0, x1 = x0 + int(xs.min()), x0 + int(xs.max())
    y0, y1 = y0 + int(ys.min()), y0 + int(ys.max())
    alpha = np.clip((d - 8) / 16.0, 0, 1)
    alpha[:y0, :] = 0; alpha[y1 + 1:, :] = 0; alpha[:, :x0] = 0; alpha[:, x1 + 1:] = 0
    A = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(3))
    out = Image.fromarray(np.dstack([np.array(im), np.array(A)]), 'RGBA').crop((x0, y0, x1 + 1, y1 + 1))
    w, h = out.size
    raw = h / w
    # NEVER stretch more than 2%: an 11% vertical stretch turns every circle into
    # an egg and every glyph tall/thin (user 2026-12-04: "整体都有一点拉长 ... 圈画不圆").
    # Taller-than-target is free: crop the height. Shorter-than-target cannot be fixed
    # without distortion -> reject the candidate and regenerate.
    if raw >= ratio:
        nh = int(round(w * ratio))
        top = (h - nh) // 2
        out = out.crop((0, top, w, top + nh))
        if raw - ratio > 0.06:
            print(f'!! raw {raw:.3f} is far taller than {ratio} — check nothing got cut '
                  f'(trimmed {h - nh}px, {(h-nh)/h*100:.1f}% of height)')
    elif raw >= ratio * (1 - MAX_STRETCH):
        nh = int(round(w * ratio))
        out = out.resize((w, nh), Image.LANCZOS)
        print(f'   nudged {(ratio/raw-1)*100:.1f}% taller (below {MAX_STRETCH*100:.1f}%, invisible)')
    else:
        raise SystemExit(f'REJECT {src}: raw_ratio={raw:.3f}, would need '
                         f'{(ratio/raw-1)*100:.1f}% vertical stretch. Regenerate taller.')
    out.save(dst)
    return out.size, raw


if __name__ == '__main__':
    for i, a in enumerate(sys.argv):
        if a == '--max-stretch':
            MAX_STRETCH = float(sys.argv[i + 1]) / 100.0
    src = sys.argv[1]
    base = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else src.replace('.png', '_cut.png')
    size, before = cut(src, base)
    print(f'{base} {size} raw_ratio={before:.3f} -> {size[1]/size[0]:.3f}')
    if '--prev' in sys.argv:
        im = Image.open(base)
        pad = 80
        prev = Image.new('RGB', (im.width + pad * 2, im.height + pad * 2), (244, 242, 237))
        prev.paste(im, (pad, pad), im)
        pp = base.replace('.png', '_prev.jpg')
        prev.save(pp, 'JPEG', quality=93)
        print('preview', pp, prev.size)