p = "/root/evans-folio/index.html"
s = open(p, encoding="utf-8").read()

# --- CSS: 场景照片墙 ---
anchor = "  /* 场景卡带 */"
css = """  /* 场景照片墙 */
  .wall{display:grid;gap:2.4mm}
  .wrow{display:grid;gap:2.4mm}
  .wrow figure{margin:0;position:relative;overflow:hidden;border:1px solid var(--line2);background:#0a0a0a}
  .wrow img{width:100%;height:100%;object-fit:cover;display:block;filter:contrast(1.03)}
  .wrow .cap{position:absolute;left:0;right:0;bottom:0;padding:1.1mm 1.5mm 1.2mm;font-size:1.7mm;letter-spacing:.1em;
      color:#E8E5E2;background:linear-gradient(0deg,rgba(0,0,0,.9) 30%,rgba(0,0,0,0))}
  .wrow .idx{position:absolute;left:0;top:0;padding:.75mm 1.3mm .9mm;font-size:1.5mm;letter-spacing:.14em;
      color:rgba(255,255,255,.72);background:rgba(0,0,0,.5);font-variant-numeric:tabular-nums}
  /* 命题列表 + 人格条 */
  .props{display:grid;grid-template-columns:repeat(6,1fr);gap:1.8mm 3mm}
  .props span{font-size:1.95mm;letter-spacing:.04em;color:#9A9691}
  .props span i{font-style:normal;color:var(--red);font-size:1.45mm;letter-spacing:.1em;margin-right:1.3mm;font-variant-numeric:tabular-nums}
  .pw{display:grid;grid-template-columns:1fr 1fr;gap:1.3mm 5mm}
  .pw .r{display:grid;grid-template-columns:11mm 1fr 6mm;align-items:center;gap:1.6mm;font-size:1.9mm;color:#8F8B86}
  .pw .r .bar{height:1.3mm;background:rgba(255,255,255,.08);position:relative}
  .pw .r .bar i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(90deg,rgba(255,58,46,.5),rgba(255,58,46,.95))}
  .pw .r em{font-style:normal;font-size:1.5mm;color:#5F5B58;text-align:right;font-variant-numeric:tabular-nums}
"""
assert anchor in s
s = s.replace(anchor, css + anchor, 1)

start = s.index("<!-- ============ 06 SCENARIOS ============ -->")
end = s.index("<!-- ============ 07 IMPLEMENTATION ============ -->")
wm = "SCENE × 场景 × SILENCE × 沉默 × SCENE × 场景 × SILENCE × 沉默 × " * 8


def fig(n, num, cap=None):
    c = f'<figcaption class="cap">{cap}</figcaption>' if cap else ""
    return (f'<figure><img src="assets/sc{n}.jpg" alt=""><span class="idx">{num}</span>{c}</figure>')


rows = [
    ("78fr 50fr 52fr", 40, [(8, "01", "公园下棋 · 关系图谱与社交分寸"), (2, "02", None), (3, "03", None)]),
    ("52fr 74fr 54fr", 35, [(1, "04", "阳台园艺 · 陪伴但不评论"), (4, "05", None), (5, "06", None)]),
    ("40fr 62fr 78fr", 35, [(6, "07", "旧相册 · 叙事补全与回忆确认"), (7, "08", None), (9, "09", None)]),
]
wall = "\n      ".join([
    '<div class="wrow" style="grid-template-columns:%s;height:%dmm">%s</div>' % (
        cols, h, "".join(fig(*f) for f in fs))
    for cols, h, fs in rows
])

props = [("01", "归家"), ("02", "一杯水"), ("03", "深夜"), ("04", "收手"), ("05", "沉默"), ("06", "讲故事"),
         ("07", "传承"), ("08", "来电"), ("09", "跌倒"), ("10", "陈兰"), ("11", "138 → 5"), ("12", "第三条路")]
props_html = "\n          ".join([f'<span><i>{a}</i>{b}</span>' for a, b in props])

vec = [("主动", 46), ("节奏", 62), ("密度", 38), ("结构", 71), ("温暖", 78), ("共情", 84), ("正式", 34), ("俏皮", 26)]
pw = "\n            ".join([
    f'<div class="r"><span>{k}</span><div class="bar"><i style="width:{v}%"></i></div><em>{v}</em></div>'
    for k, v in vec
])

page6 = f"""<!-- ============ 06 SCENARIOS ============ -->
<section class="page">
  <div class="wm">{wm}</div>
  <div class="pad flow">
    <div class="head">
      <div class="bar"></div>
      <div><h2>九帧生活 · 十二个命题</h2><div class="en">Scenarios · Where Silence Has To Be Decided</div></div>
      <div class="no">06 / 07</div>
    </div>

    <div class="wall" style="margin-top:3mm">
      {wall}
    </div>

    <div style="display:grid;grid-template-columns:1fr 94mm;gap:9mm">
      <div>
        <div class="chip">■ 十二个命题 <em>/ 每一张场景卡都是一次「该不该介入」</em></div>
        <div class="props" style="margin-top:2.6mm">
          {props_html}
        </div>
        <p class="sm" style="font-size:2.05mm;margin-top:2.8mm">从「归家」到「第三条路」，同一套分寸感引擎在十二个日常里给出十二种不同的克制：该说的说，不该说的，连犹豫都不外露。</p>
      </div>
      <div>
        <div class="chip">■ 千人千面 <em>/ 八维交互人格</em></div>
        <div class="pw" style="margin-top:2.8mm">
            {pw}
        </div>
        <p class="sm" style="font-size:1.95mm;margin-top:2.4mm">内向的用户得到更安静的 Evans，焦虑的用户得到更慢的节奏——换硬件时迁移的是一份被自己养成的人格。</p>
      </div>
    </div>

    <div class="facts" style="grid-template-columns:repeat(4,1fr);gap:6mm;margin-top:0">
      <div><b class="num">15</b><span>场景脚本 · S01—S15</span></div>
      <div><b class="num">9</b><span>帧生活切片</span></div>
      <div><b class="num">5<i style="font-style:normal;font-size:2.6mm;color:#6B6763;letter-spacing:.1em"> MIN</i></b><span>看完一套完整判断</span></div>
      <div><b class="num">4</b><span>块屏组成的展演装置</span></div>
    </div>
  </div>
  <div class="foot"><span>EVANS · 使用场景</span><span>06</span></div>
</section>

"""

s = s[:start] + page6 + s[end:]
open(p, "w", encoding="utf-8").write(s)
print("ok", len(s))