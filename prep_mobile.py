from PIL import Image
import numpy as np, pathlib

SRC = pathlib.Path('/root/evans-folio/mobile_shots')
DST = pathlib.Path('/root/evans-folio/assets')

def prep(name, out, width, lo=22, hi=252, q=88, gamma=1.0):
    im = Image.open(SRC/name).convert('RGB')
    if im.width != width:
        im = im.resize((width, round(im.height*width/im.width)), Image.LANCZOS)
    a = np.array(im).astype(np.float32)
    lum = a.mean(axis=2)
    p_lo = float(np.percentile(lum, 55))
    p_hi = float(np.percentile(lum, 99.7))
    if p_hi - p_lo < 8:
        p_hi = p_lo + 8
    k = (hi - lo) / (p_hi - p_lo)
    a = (a - p_lo) * k + lo
    a = np.clip(a, 0, 255)
    if gamma != 1.0:
        a = 255 * (a/255) ** gamma
    im = Image.fromarray(a.astype(np.uint8))
    p = DST/out
    im.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
    print(out, im.size, round(p.stat().st_size/1024), 'KB', f'lo={p_lo:.0f} hi={p_hi:.0f}')

prep('home.png',       'm_home.jpg',     900)
prep('modules.png',    'm_modules.jpg',  900)
prep('timeline.png',   'm_timeline.jpg', 900)
prep('devices.png',    'm_devices.jpg',  900)
prep('profile.png',    'm_profile.jpg',  760)
prep('card_story.png', 'm_c_story.jpg',  760)
prep('card_guard.png', 'm_c_guard.jpg',  760)
prep('card_graph.png', 'm_c_graph.jpg',  760)