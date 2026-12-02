from PIL import Image, ImageEnhance
import pathlib

SRC = pathlib.Path('/root/evans-folio/mobile_shots')
DST = pathlib.Path('/root/evans-folio/assets')

def prep(name, out, width, gamma=0.80, bright=1.14, contrast=1.04, q=88):
    im = Image.open(SRC/name).convert('RGB')
    if im.width != width:
        im = im.resize((width, round(im.height*width/im.width)), Image.LANCZOS)
    lut = [min(255, int(((i/255)**gamma)*255*bright)) for i in range(256)]
    im = im.point(lut*3)
    im = ImageEnhance.Contrast(im).enhance(contrast)
    p = DST/out
    im.save(p, 'JPEG', quality=q, optimize=True, progressive=True)
    print(out, im.size, round(p.stat().st_size/1024), 'KB')

prep('home.png',      'm_home.jpg',    900)
prep('modules.png',   'm_modules.jpg', 900, gamma=0.68, bright=1.32, contrast=1.14)
prep('timeline.png',  'm_timeline.jpg',900)
prep('devices.png',   'm_devices.jpg', 900)
prep('profile.png',   'm_profile.jpg', 760)
prep('card_story.png','m_c_story.jpg', 760)
prep('card_guard.png','m_c_guard.jpg', 760)
prep('card_graph.png','m_c_graph.jpg', 760, gamma=0.74, bright=1.22, contrast=1.1)