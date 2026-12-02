#!/usr/bin/env python3
"""Page-04 assets from the original src/cot code.

Grade rule: lift highlights with 1-(1-x)^n so true blacks stay black (no gray veil),
then a mild contrast, a highlight rolloff and a very light vignette.
"""
from PIL import Image, ImageEnhance
import numpy as np, os

F = "/root/evans-folio/shots_cot/frames"
A = "/root/evans-folio/assets"


def grade(im, lift=2.1, contrast=1.15, pivot=0.16, vig=0.18, sat=1.12, roll=1.8, w=2000, midtone=0):
    im = im.convert("RGB")
    a = np.asarray(im, dtype=np.float32) / 255.0
    a = 1.0 - np.power(1.0 - a, lift)
    a = (a - pivot) * contrast + pivot
    if midtone:
        p50 = float(np.percentile(a.mean(2), 50)) or 1e-3
        a = a * min(max(midtone / 255.0 / p50, 0.5), 3.2)
    if roll > 0:
        t = 0.60
        hi = np.clip((a - t) / (1 - t), 0, None)
        a = np.where(a > t, t + (1 - t) * (1 - np.exp(-hi * roll)), a)
    h, wd = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:wd]
    r = np.sqrt(((xx - wd / 2) / (wd / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 1.4142
    a *= (1.0 - vig * np.power(r, 2.0))[..., None]
    a = np.clip(a, 0, 1)
    out = Image.fromarray((a * 255).astype(np.uint8))
    out = ImageEnhance.Color(out).enhance(sat)
    if w:
        out = out.resize((w, round(w * out.size[1] / out.size[0])), Image.LANCZOS)
    return out


def crop(src, box, name, **kw):
    im = Image.open(src)
    W, H = im.size
    l, t, r, b = box
    im = im.crop((int(l * W), int(t * H), int(r * W), int(b * H)))
    im = grade(im, **kw)
    p = os.path.join(A, name)
    im.save(p, quality=92, subsampling=1)
    print(name, im.size, round(im.size[0] / im.size[1], 3), round(os.path.getsize(p) / 1024), "KB")


def center_crop(src, out, target=1.11, **kw):
    im = Image.open(src)
    W, H = im.size
    want_w = int(H * target)
    if want_w <= W:
        l = (W - want_w) // 2
        im = im.crop((l, 0, l + want_w, H))
    else:
        want_h = int(W / target)
        t = (H - want_h) // 2
        im = im.crop((0, t, W, t + want_h))
    im = grade(im, **kw)
    p = os.path.join(A, out)
    im.save(p, quality=92, subsampling=1)
    print(out, im.size, round(im.size[0] / im.size[1], 3), round(os.path.getsize(p) / 1024), "KB")


S15 = F + "/s15_15000.png"
# 大图：整屏判断现场
crop(S15, (0.0, 0.10, 1.0, 0.958), "cot_s15.jpg", lift=2.05, contrast=1.12, vig=0.12, w=2200, midtone=26, roll=3.0)
# 小图 1：S05 三维链路（另一场景，不与大图重复）
crop("shots_cot/s05.png", (0.10, 0.13, 0.62, 0.96), "cot_sc5.jpg", lift=2.4, contrast=1.10, vig=0.14, w=1200, midtone=44)
# 小图 2：六层思维图谱
center_crop("assets/exp_mind.jpg", "cot_layers.jpg", 1.11, lift=1.10, contrast=1.08, vig=0.14, w=1200, midtone=56)
# 小图 3：家属端通报
center_crop("assets/ui_emergency.jpg", "cot_family.jpg", 1.11, lift=1.02, contrast=1.08, vig=0.14, w=1200, midtone=50)
# 小图 1：单个感知节点特写（无文字，避免与大图重复）
crop(S15, (0.215, 0.335, 0.395, 0.665), "cot_node.jpg", lift=2.2, contrast=1.16, vig=0.10, w=1000, midtone=40)
