from PIL import Image, ImageEnhance, ImageOps
import os

OUT = "/root/evans-folio/assets"
JOBS = [
    ("frames/mind_2.png", "exp_mind.jpg", 2200),
    ("frames/s02_2.png", "exp_chain.jpg", 2200),
    ("frames/arch_2.png", "exp_arch.jpg", 2400),
    ("frames/night_1.png", "exp_night.jpg", 2200),
]

for src, dst, width in JOBS:
    p = os.path.join("/root/evans-folio", src)
    im = Image.open(p).convert("RGB")
    # 提亮细线：先自动拉伸，再压 gamma 让暗部线条浮起来
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Brightness(im).enhance(2.6)
    im = ImageEnhance.Contrast(im).enhance(1.15)
    w, h = im.size
    im = im.resize((width, int(h * width / w)), Image.LANCZOS)
    im.save(os.path.join(OUT, dst), quality=86, optimize=True, progressive=True)
    print(dst, im.size, os.path.getsize(os.path.join(OUT, dst)) // 1024, "KB")