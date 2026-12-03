# -*- coding: utf-8 -*-
"""截屏 → 提亮（只在屏幕内算百分位）→ 套极简手机壳（硬边细线，无投影）→ assets/m7_NN.jpg"""
from PIL import Image, ImageDraw
import numpy as np, pathlib

SRC = pathlib.Path('/root/evans-folio/ui_shots7')
DST = pathlib.Path('/root/evans-folio/assets')
BEZ, PAD = 13, 6

def grade(im: Image.Image, lo=26, hi=250, kmax=2.2) -> Image.Image:
    a = np.array(im.convert('RGB')).astype(np.float32)
    lum = a.mean(2)
    p_lo = float(np.percentile(lum, 50))
    p_hi = float(np.percentile(lum, 99.6))
    if p_hi - p_lo < 6: p_hi = p_lo + 6
    k = min(kmax, (hi - lo) / (p_hi - p_lo))
    a = np.clip((a - p_lo) * k + lo, 0, 255)
    a = np.where(a > 232, 232 + (a - 232) * 0.42, a)     # 高光回卷
    print(f'  k={k:.2f} p50={p_lo:.0f} p99.6={p_hi:.0f}', end=' ')
    return Image.fromarray(a.astype(np.uint8))

def shell(src: Image.Image) -> Image.Image:
    w, h = src.size
    ss = 4
    W, H = (w + 2*(BEZ+PAD))*ss, (h + 2*(BEZ+PAD))*ss
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    r_out = 30*ss
    d.rounded_rectangle([0, 0, W-1, H-1], radius=r_out, fill=(244, 243, 238, 255))
    b0 = PAD*ss
    d.rounded_rectangle([b0, b0, W-1-b0, H-1-b0], radius=24*ss, fill=(11, 10, 9, 255))
    s0 = (PAD+BEZ)*ss
    sc = src.convert('RGB').resize((w*ss, h*ss), Image.LANCZOS).convert('RGBA')
    mask = Image.new('L', (w*ss, h*ss), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w*ss-1, h*ss-1], radius=12*ss, fill=255)
    canvas.paste(sc, (s0, s0), mask)
    d.rounded_rectangle([0, 0, W-1, H-1], radius=r_out, outline=(22, 20, 15, 80), width=2*ss)
    return canvas.resize((W//ss, H//ss), Image.LANCZOS)

for i in range(1, 12):
    im = grade(Image.open(SRC/f's{i:02d}.png'))
    im = shell(im)
    bg = Image.new('RGB', im.size, (244, 243, 238))
    bg.paste(im, (0, 0), im)
    im = bg.resize((620, round(bg.height*620/bg.width)), Image.LANCZOS)
    p = DST/f'm7_{i:02d}.jpg'
    im.save(p, 'JPEG', quality=88, optimize=True, progressive=True)
    a = np.array(im.convert('RGB')).astype(float).mean(2)
    print(f'm7_{i:02d} {im.size} {p.stat().st_size//1024}KB mean={a.mean():.0f} p1={np.percentile(a,1):.0f} p50={np.percentile(a,50):.0f}')