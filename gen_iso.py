import os

OUT = "/root/evans-folio/frag"
os.makedirs(OUT, exist_ok=True)

# 三条轴：认知 / 叙事 / 关系；每条轴三块“证据板”
AXES = [
    ("认知", "COGNITION", ["assets/ui_home.jpg", "assets/scene6.jpg", "assets/ic3.jpg"]),
    ("叙事", "NARRATIVE", ["assets/scene1.jpg", "assets/card06.jpg", "assets/scene8.jpg"]),
    ("关系", "RELATION", ["assets/scene2.jpg", "assets/scene5.jpg", "assets/hw_pair.jpg"]),
]
PW, PH = 48.0, 28.0
GX, GY = 7.0, 9.0

rows = []
for i, (zh, en, imgs) in enumerate(AXES):
    top = i * (PH + GY)
    cells = []
    for j, src in enumerate(imgs):
        left = j * (PW + GX)
        cells.append(
            f'<figure class="pl" style="left:{left:.1f}mm;top:{top:.1f}mm;width:{PW}mm;height:{PH}mm">'
            f'<img src="{src}" alt="">'
            f'<figcaption><i>{j+1:02d}</i></figcaption></figure>'
        )
    # 轴线 + 轴标签（放在每行左端外侧）
    rows.append(''.join(cells))

iso = (
    '<div class="iso-wrap">'
    '<div class="iso-plane">'
    '<div class="iso-grid"></div>'
    + "".join(rows) +
    '</div></div>'
)
open(os.path.join(OUT, "iso_wall.html"), "w").write(iso)
print("written", len(iso))