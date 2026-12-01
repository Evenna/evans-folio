import io, re

p = "/root/evans-folio/index.html"
src = open(p, encoding="utf-8").read()

# ---------- 1. CSS: add collage idx + card grid ----------
css_anchor = "  .strip figcaption{"
css_new = """  .collage .idx{position:absolute;left:0;top:0;padding:.8mm 1.4mm 1mm;font-size:1.55mm;letter-spacing:.16em;
      color:#EDEBE8;background:rgba(0,0,0,.62);font-variant-numeric:tabular-nums}
  .collage figure.key{border-color:rgba(255,58,46,.55)}
  .collage figure.key .idx{background:var(--red);color:#0B0B0B}
  /* 场景卡带 */
  .cgrid{display:grid;grid-template-columns:repeat(8,1fr);gap:1.7mm}
  .cgrid figure{margin:0}
  .cgrid img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block;border:1px solid var(--line2);
      filter:brightness(1.06) contrast(1.02)}
  .cgrid figcaption{display:flex;align-items:baseline;gap:1.2mm;margin-top:1.3mm;font-size:1.85mm;
      letter-spacing:.08em;color:#9A9691;white-space:nowrap}
  .cgrid figcaption b{font-weight:400;font-size:1.45mm;letter-spacing:.12em;color:var(--red)}
  .vcrow{display:grid;grid-template-columns:11mm 1fr 6mm;align-items:center;gap:2mm;margin-bottom:1.5mm}
  .vcrow span{font-size:2mm;color:#8F8B86;letter-spacing:.04em}
  .vcrow .bar{height:1.4mm;background:rgba(255,255,255,.08);position:relative}
  .vcrow .bar i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,rgba(255,58,46,.5),rgba(255,58,46,.95))}
  .vcrow em{font-style:normal;font-size:1.55mm;color:#5F5B58;text-align:right;font-variant-numeric:tabular-nums}
  .slist{display:grid;gap:2mm}
  .slist div{font-size:2mm;line-height:1.5;color:#9A9691}
  .slist i{font-style:normal;color:var(--red);font-size:1.6mm;letter-spacing:.12em;margin-right:2.2mm}
"""
assert css_anchor in src
src = src.replace(css_anchor, css_new + css_anchor, 1)

# ---------- 2. page 04: 3D WebGL frame into the strip ----------
old4 = """      <figure><img src="assets/exp_chain.jpg" style="height:48mm"><figcaption>推理链 · 一条 query 从输入到执行的完整轨迹</figcaption></figure>"""
new4 = """      <figure class="w3d"><img src="assets/exp_chain3d.png" style="height:48mm"><figcaption>WebGL 三维链路 · 六层思考节点实时跑动，随 query 逐层点亮</figcaption></figure>"""
assert old4 in src
src = src.replace(old4, new4, 1)
old4b = """    <div class="strip" style="grid-template-columns:repeat(3,1fr);margin-top:5mm">
      <figure><img src="assets/exp_mind.jpg" style="height:48mm"><figcaption>思维图谱 · 六层思考节点的实时展开</figcaption></figure>"""
new4b = """    <div class="strip" style="grid-template-columns:1.32fr 1fr 1fr;margin-top:5mm">
      <figure><img src="assets/exp_mind.jpg" style="height:48mm"><figcaption>思维图谱 · 六层思考节点的实时展开</figcaption></figure>"""
assert old4b in src
src = src.replace(old4b, new4b, 1)

# ---------- 3. rebuild page 06 ----------
start = src.index("<!-- ============ 06 SCENARIOS ============ -->")
end = src.index("<!-- ============ 07 IMPLEMENTATION ============ -->")

wm = "SCENE × 场景 × SILENCE × 沉默 × SCENE × 场景 × SILENCE × 沉默 × " * 8

def panel(src_, l, t, w, h, cap=None, num=None, key=False):
    cls = ' class="key"' if key else ""
    s = f'<figure{cls} style="left:{l}mm;top:{t}mm;width:{w}mm;height:{h}mm"><img src="assets/{src_}">'
    if cap:
        s += f'<figcaption class="cap">{cap}</figcaption>'
    if num:
        s += f'<span class="idx">{num}</span>'
    return s + "</figure>"

collage = "\n          ".join([
    panel("scene8.jpg", 0, 0, 108, 62, "公园下棋 · 关系图谱与社交分寸", "01", True),
    panel("card03.jpg", 112, 0, 67, 38, None, "02"),
    panel("card05.jpg", 112, 42, 32.5, 18, None, "03"),
    panel("card09.jpg", 146.5, 42, 32.5, 18, None, "04"),
    panel("scene1.jpg", 0, 66, 52, 36, "园艺独处 · 陪伴但不评论", "05"),
    panel("scene6.jpg", 56, 66, 52, 36, "旧相册 · 叙事补全与回忆确认", "06"),
    panel("card12.jpg", 112, 64, 67, 38, None, "07"),
])

cards = [
    ("card01", "归家", "01"), ("card02", "一杯水", "02"), ("card04", "传承", "03"),
    ("card06", "沉默", "04"), ("card07", "讲故事", "05"), ("card08", "来电", "06"),
    ("card10", "陈兰", "07"), ("card11", "138 → 5", "08"),
]
cgrid = "\n        ".join([
    f'<figure><img src="assets/{f}.jpg"><figcaption><b>{n}</b>{name}</figcaption></figure>'
    for f, name, n in cards
])

vec = [("主动", 46), ("节奏", 62), ("密度", 38), ("结构", 71), ("温暖", 78), ("共情", 84), ("正式", 34), ("俏皮", 26)]
vecrows = "\n          ".join([
    f'<div class="vcrow"><span>{k}</span><div class="bar"><i style="width:{v}%"></i></div><em>{v}</em></div>'
    for k, v in vec
])

steps = [
    ("STEP 01", "愿景片建立情绪铺垫"),
    ("STEP 02", "选场景、点一条典型 query"),
    ("STEP 03", "屏 1：它怎么想"),
    ("STEP 04", "屏 2：它怎么做，或不做什么"),
    ("STEP 05", "对实体 Evans 说一句话"),
]
slist = "\n            ".join([f'<div><i>{a}</i>{b}</div>' for a, b in steps])

page6 = f"""<!-- ============ 06 SCENARIOS ============ -->
<section class="page">
  <div class="wm">{wm}</div>
  <div class="pad flow">
    <div class="head">
      <div class="bar"></div>
      <div><h2>使用场景矩阵</h2><div class="en">Scenarios · Twelve Propositions of Silence</div></div>
      <div class="no">06 / 07</div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 74mm;gap:8mm;margin-top:4mm">
      <div>
        <div class="collage" style="height:102mm">
          {collage}
        </div>
      </div>

      <div style="display:flex;flex-direction:column;height:102mm">
        <div class="chip">■ 千人千面 <em>/ 八维交互人格</em></div>
        <div style="margin-top:3.2mm">
          {vecrows}
        </div>
        <p class="sm" style="font-size:2mm;margin-top:2.6mm">内向的用户得到更安静的 Evans，焦虑的用户得到更慢的节奏。换硬件时，用户迁移的是数据，和一个被自己养成的 AI 人格。</p>

        <div class="chip" style="margin-top:auto">■ 展演装置 <em>/ 四块屏 · 五个步骤</em></div>
        <div class="slist" style="margin-top:2.6mm">
            {slist}
        </div>
      </div>
    </div>

    <div>
      <div style="display:flex;align-items:baseline;margin-bottom:2.4mm">
        <div class="chip" style="margin-bottom:0">■ 十二个场景卡 <em>/ 每一张都是一次「该不该介入」</em></div>
        <div class="sm" style="margin-left:auto;font-size:1.9mm;color:#5F5B58;letter-spacing:.14em">归家 · 一杯水 · 深夜 · 收手 · 沉默 · 讲故事 · 传承 · 来电 · 跌倒 · 陈兰 · 138 → 5 · 第三条路</div>
      </div>
      <div class="cgrid">
        {cgrid}
      </div>
    </div>
  </div>
  <div class="foot"><span>EVANS · 使用场景</span><span>06</span></div>
</section>

"""

src = src[:start] + page6 + src[end:]
open(p, "w", encoding="utf-8").write(src)
print("ok", len(src))