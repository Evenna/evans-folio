from PIL import Image, ImageDraw, ImageFilter
import pathlib

SRC = pathlib.Path('/root/evans-folio/ui_shots')
DST = pathlib.Path('/root/evans-folio/assets')

SW = 660                     # 屏宽
BEZ = 24                     # 边框
R_OUT, R_IN = 92, 72
BODY = (26, 26, 29)
HI = (255, 255, 255, 30)

def frame(src, out, q=90):
    im = Image.open(src).convert('RGB')
    im = im.resize((SW, round(im.height * SW / im.width)), Image.LANCZOS)
    sh = im.height
    W, H = SW + BEZ * 2, sh + BEZ * 2

    body = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(body)
    # 机身（带极轻渐变：上亮下暗）
    for y in range(H):
        t = y / H
        c = tuple(int(BODY[i] * (1.10 - 0.18 * t)) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    mask_body = Image.new('L', (W, H), 0)
    ImageDraw.Draw(mask_body).rounded_rectangle([0, 0, W - 1, H - 1], R_OUT, fill=255)
    canvas = Image.new('RGB', (W, H), (245, 243, 238))
    canvas.paste(body, (0, 0), mask_body)

    # 屏幕
    mask = Image.new('L', (SW, sh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, SW - 1, sh - 1], R_IN, fill=255)
    canvas.paste(im, (BEZ, BEZ), mask)

    d = ImageDraw.Draw(canvas)
    # 灵动岛
    iw, ih = int(SW * 0.29), 20
    ix, iy = BEZ + (SW - iw) // 2, BEZ + 9
    d.rounded_rectangle([ix, iy, ix + iw, iy + ih], ih // 2, fill=(0, 0, 0))

    # 外圈高光
    d.rounded_rectangle([0, 0, W - 1, H - 1], R_OUT, outline=HI, width=2)
    d.rounded_rectangle([BEZ - 1, BEZ - 1, BEZ + SW, BEZ + sh], R_IN + 1, outline=(0, 0, 0, 120), width=2)

    # 侧键
    d.rounded_rectangle([-2, int(H * .20), 2, int(H * .30)], 2, fill=(70, 70, 74))
    d.rounded_rectangle([-2, int(H * .34), 2, int(H * .40)], 2, fill=(70, 70, 74))
    d.rounded_rectangle([W - 3, int(H * .24), W + 1, int(H * .36)], 2, fill=(70, 70, 74))

    # 柔和投影
    shadow = Image.new('RGBA', (W + 60, H + 60), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle([30, 36, W + 30, H + 30], R_OUT + 6, fill=(20, 18, 14, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    base = Image.new('RGB', shadow.size, (245, 243, 238))
    base.paste(shadow, (0, 0), shadow)
    base.paste(canvas, (30, 30))
    base.save(DST / out, 'JPEG', quality=q, optimize=True, progressive=True)
    return base.size

for i in range(1, 12):
    print(i, frame(SRC / f's{i:02d}.png', f'ui_{i:02d}.jpg'))