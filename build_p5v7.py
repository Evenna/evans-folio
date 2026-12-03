# -*- coding: utf-8 -*-
"""p5 v7：白纸图纸页
结构：标题块(左上) + 四端轴测(沿轴阶梯) + 11 屏沿斜轴阶梯 + 斜轴即时间轴(时刻直接标在轴上)
      + 注记①②③④(右) + 索引 01–11(右上) + 黑底说明块 + 图签(右下) + 页脚
命令：python3 build_p5v7.py && python3 splice_p5.py p5v7
"""
import pathlib

S = 0.293
X0, Y0 = 14.0, 116.0
def ay(x): return Y0 - S * (x - X0)
AR = 1308 / 620.0

ABOVE = [(1, 'm7_01', 32, 14), (2, 'm7_02', 24, 54), (3, 'm7_03', 24, 84),
         (4, 'm7_04', 18, 114), (5, 'm7_05', 18, 138)]
BELOW = [(6, 'm7_06', 18, 14), (7, 'm7_07', 24, 38), (8, 'm7_08', 24, 68),
         (9, 'm7_09', 34, 98), (10, 'm7_10', 34, 138), (11, 'm7_11', 24, 178)]

blocks = []
for n, img, w, x in ABOVE:                       # 上方：按最靠近轴的右缘留 4mm
    h = w * AR
    blocks.append(dict(n=n, img=img, w=w, h=h, x=x, y=ay(x + w) - 4 - h))
for n, img, w, x in BELOW:                       # 下方：按最靠近轴的左缘留 4mm
    h = w * AR
    blocks.append(dict(n=n, img=img, w=w, h=h, x=x, y=ay(x) + 4))

HOUR = 230 / 16.0
def hx(hh): return 14 + (hh - 6) * HOUR
NODES = [(8.25, '08:15'), (13.75, '13:45'), (21.0, '21:00')]

PHASES = [(35, '〇一 · 早安 · 一眼看懂今天'),
          (95, '〇二 · 白天 · 六件事摊开'),
          (135, '〇三 · 夜里 · 回看这一天'),
          (175, '〇四 · 家属 · 只看被授权')]

IDX = [('01', '今天', '3,421 步 · 七个半小时'), ('02', '六件事', '六块功能各占一屏'),
       ('03', '这些人', '关系图谱 · 三环'), ('04', '三件事', '今天只做三件'),
       ('05', '六十年', '自传 · 41 篇'), ('06', '这七天', '守护 · 没有异常'),
       ('07', '那通电话', '纪要 · 原声保留'), ('08', '这个月', '结余 2,840'),
       ('09', '一条线', '一天按小时排'), ('10', '二十台', '设备 · 全部在线'),
       ('11', '本人', '李建国 · 68 岁')]

NOTES = ['一句人话当标题，一个数字当主视觉，正文压到 12 pt 以下；一屏只留一个主张。',
         '分组不靠卡片：整屏一片暖光，内容直接躺在光上，靠 4% 白开窗与明度差分块。',
         '细线图标 1.2 px，圆头，单色；页面上找不到第二个彩色图标。',
         '唯一强调色赭红只出现两次：一个关键数字，一颗按钮。']
CIRC = ['①', '②', '③', '④']

def axo1():  # 佩戴端
    return '''<path d="M6 20 l7 -4 7 4 -7 4 z"/><path d="M6 20 v5 l7 4 7 -4 v-5"/>
    <path d="M13 24 v5"/><circle cx="13" cy="31" r="2.2"/>
    <path d="M9.4 12.6 a5 5 0 0 1 7.2 0M7.4 10.2 a8 8 0 0 1 11.2 0"/>'''
def axo2():  # 云端
    return '''<path d="M5 18 l6 -3.4 6 3.4 -6 3.4 z"/><path d="M5 18 v5.4 l6 3.4 6 -3.4 V18"/>
    <path d="M17 14.6 v5.4" stroke-dasharray="1 .8"/>
    <circle cx="22" cy="8" r="1.9"/><circle cx="28" cy="12.6" r="1.9"/><circle cx="24" cy="18.4" r="1.9"/>
    <path d="M20.4 9.4 23 11.6M25.6 14 24.2 16.4" stroke-dasharray="1.2 .9"/>'''
def axo3():  # 手机端
    return '''<path d="M7 15 l8 -4.4 8 4.4 v11 l-8 4.4 -8 -4.4 z"/>
    <path d="M15 10.6 v15.2M9.4 15.4 l5.6 -3 5.6 3"/>
    <path d="M9.6 17.4 h3.2M9.6 19.4 h4.4M9.6 21.4 h2.6"/>'''
def axo4():  # 家属授权
    return '''<path d="M14 8 l8 3 v7.4 c0 5.2 -4.4 8.4 -8 9.6 -3.6 -1.2 -8 -4.4 -8 -9.6 V11 z"/>
    <path d="M11.4 16.6 l2 2 3.4 -3.8"/>'''
AXO = [('Ⅰ', '佩戴端', '采集', axo1()), ('Ⅱ', '云端', '理解与记忆', axo2()),
       ('Ⅲ', '手机端', '回看', axo3()), ('Ⅳ', '家属', '授权', axo4())]
AXO_X = [160, 180.5, 201, 221.5]
AXO_W = 19.0

o = []
o.append('<!-- ============ 05 MOBILE ============ -->')
o.append('<section class="page paper flush p5p">')
o.append('  <div class="p-grid"></div>')
o.append('  <div class="p-edge"></div>')
o.append('  <div class="pad" style="padding:0">')

# —— 斜轴（同时是时间轴）+ 时刻 + 四个轴测引出线
o.append('    <svg class="ax-svg" viewBox="0 0 297 132">')
o.append(f'      <line x1="{X0}" y1="{ay(X0):.2f}" x2="244" y2="{ay(244):.2f}" stroke="#16140F" stroke-width=".34"/>')
o.append('      <g stroke="#16140F" stroke-width=".2">')
for hh in range(6, 23):
    y = ay(hx(hh)); L = 2.9 if hh % 2 == 0 else 1.7
    o.append(f'        <line x1="{hx(hh):.2f}" y1="{y:.2f}" x2="{hx(hh):.2f}" y2="{y + L:.2f}"/>')
o.append('      </g>')
for hh in range(6, 23, 2):
    o.append(f'      <text class="hr" x="{hx(hh):.2f}" y="{ay(hx(hh)) - .95:.2f}">{hh:02d}</text>')
for hh, lab in NODES:
    x, y = hx(hh), ay(hx(hh))
    o.append(f'      <rect x="{x - 1.05:.2f}" y="{y - 1.05:.2f}" width="2.1" height="2.1" fill="#B4352C"/>')
    if lab == '13:45':
        o.append(f'      <text class="tm" x="{x - 1.45:.2f}" y="{y + .55:.2f}" text-anchor="end">{lab}</text>')
    else:
        o.append(f'      <text class="tm" x="{x + 1.45:.2f}" y="{y + .55:.2f}">{lab}</text>')
for i, cx in enumerate(AXO_X):                    # 四端 → 轴的短引出线
    ctop = ay(cx + AXO_W) - 3.4 - 13.4
    mid = cx + AXO_W / 2
    o.append(f'      <line x1="{mid:.2f}" y1="{ctop + 13.4:.2f}" x2="{mid:.2f}" y2="{ay(mid) - .6:.2f}" '
             f'stroke="#16140F" stroke-width=".16" stroke-dasharray="1.2 .9"/>')
o.append('    </svg>')

# —— 标题
o.append('''    <div class="ttl">
      <div class="vk">EV-05 / SECOND SCREEN / 11 SCREENS</div>
      <h2>手机端<span>第二块屏</span></h2>
      <p class="sub">十一块屏，一句人话当标题，一个数字当主视觉。界面按时间挂在这条轴上。</p>
    </div>''')

# —— 四端轴测（沿轴阶梯，贴着轴的上方）
for (n, nm, sub, svg), cx in zip(AXO, AXO_X):
    ctop = ay(cx + AXO_W) - 3.4 - 13.4
    o.append(f'''    <figure class="axo" style="left:{cx}mm;top:{ctop:.2f}mm">
      <figcaption><i>{n}</i>{nm}<s>{sub}</s></figcaption>
      <svg viewBox="0 0 34 24">{svg}</svg>
    </figure>''')

# —— 十一屏
for b in blocks:
    o.append(f'    <figure class="blk" style="left:{b["x"]}mm;top:{b["y"]:.2f}mm;width:{b["w"]}mm">'
             f'<b>{b["n"]:02d}</b><img src="assets/{b["img"]}.jpg" alt=""></figure>')

b9 = [b for b in blocks if b['n'] == 9][0]
o.append(f'''    <div class="dim" style="left:{b9['x']}mm;top:{b9['y'] + b9['h'] + 2.2:.2f}mm;width:{b9['w']}mm">
      <svg viewBox="0 0 {b9['w']:.0f} 3"><path d="M0 .5 H{b9['w']:.0f}" stroke="#16140F" stroke-width=".16"/>
      <path d="M0 0 v1.1M{b9['w']:.0f} 0 v1.1" stroke="#16140F" stroke-width=".16"/></svg>
      <em>390 × 844 pt</em>
    </div>''')

# —— 竖排阶段标签
for cx, txt in PHASES:
    o.append(f'    <div class="vlab" style="left:{cx - 1.3}mm;top:{ay(cx) + 5.4:.2f}mm">{txt}</div>')

# —— 注记
for i, txt in enumerate(NOTES):
    o.append(f'    <div class="note" style="left:206mm;top:{71.8 + i * 24:.2f}mm;width:38mm">'
             f'<i>{CIRC[i]}</i><p>{txt}</p></div>')

# —— 索引
o.append('    <div class="idx">')
for k, nm, sub in IDX:
    o.append(f'      <div class="i"><span>{k}</span><b>{nm}</b><s>{sub}</s></div>')
o.append('    </div>')

# —— 黑底说明块
o.append('''    <div class="blkbox">
      <div class="vk">READ THE SCREENS</div>
      <p>十一块屏没有一块用到投影。底色是同一片暖光，卡片只是一层 4% 的白——把投影去掉，后台感就没了。</p>
      <p>标题一句话，数字一个，强调色一处；多出来的东西全部删掉。</p>
      <p>栅格 20 / 16 / 24 pt，十一块屏共用一套，换屏不换骨。</p>
    </div>''')

# —— 图签（右下，图纸惯例）
o.append('''    <div class="tb5">
      <div class="r"><div class="c" style="width:26mm"><span class="k">图名</span><span class="v">手机端 · 第二块屏</span></div><div class="c" style="width:15mm"><span class="k">图号</span><span class="v">EV-05</span></div></div>
      <div class="r"><div class="c" style="width:26mm"><span class="k">绘制</span><span class="v">张一文</span></div><div class="c" style="width:15mm"><span class="k">比例</span><span class="v">1 : 1</span></div></div>
      <div class="r"><div class="c" style="width:26mm"><span class="k">复核</span><span class="v">付志勇</span></div><div class="c" style="width:15mm"><span class="k">页</span><span class="v">05 / 08</span></div></div>
    </div>''')

# —— 页脚
o.append('    <div class="foot5">十一块屏共用一套字阶与一条分割线：大屏做判断，小屏做回看。<br>'
         '截图取自真实运行界面 390 × 844 pt，无投影、无渐变图标、无毛玻璃。</div>')

o.append('  </div>')
o.append('</section>')
pathlib.Path('/root/evans-folio/frag/p5v7.html').write_text('\n'.join(o))

css = '''/* ===== p5 v7 · 白纸图纸页 ===== */
.paper.flush .pad{position:absolute;inset:0;padding:0!important;display:block}
.p5p{background:#F7F6F2!important}
.p5p .pad{overflow:visible}
.ax-svg{position:absolute;left:0;top:0;width:297mm;height:132mm;overflow:visible;z-index:1}
.ax-svg text.hr{font-size:1.28mm;fill:#6B665E;text-anchor:middle;letter-spacing:.05em;
  paint-order:stroke;stroke:#F7F6F2;stroke-width:.6px;font-variant-numeric:tabular-nums}
.ax-svg text.tm{font-size:1.15mm;fill:#B4352C;letter-spacing:.04em;paint-order:stroke;stroke:#F7F6F2;stroke-width:.6px}
.ttl{position:absolute;left:12mm;top:10.5mm;width:118mm;z-index:4}
.vk{font-size:1.3mm;letter-spacing:.3em;color:#8E887E;text-transform:uppercase}
.ttl h2{font-size:10.2mm;font-weight:400;letter-spacing:-.01em;line-height:1;margin:2.2mm 0 0}
.ttl h2 span{font-size:4mm;font-weight:300;color:#5E5A52;margin-left:4mm;letter-spacing:.1em}
.ttl .sub{font-size:1.8mm;line-height:1.82;color:#4A463E;font-weight:300;margin-top:2.6mm;width:112mm}
/* 图签 */
.tb5{position:absolute;left:200mm;top:171mm;width:87mm;border:.22mm solid #16140F;z-index:5;background:#F7F6F2}
.tb5 .r{display:flex;height:7.32mm;border-top:.16mm solid rgba(20,18,14,.32)}
.tb5 .r:first-child{border-top:0}
.tb5 .c{padding:0 1.3mm;border-left:.16mm solid rgba(20,18,14,.32);display:flex;align-items:center;gap:1.2mm}
.tb5 .c:first-child{border-left:0}
.tb5 .k{font-size:1.05mm;letter-spacing:.2em;color:#8E887E;flex:none}
.tb5 .v{font-size:1.5mm;letter-spacing:.03em;color:#16140F}
/* 图块 */
.blk{position:absolute;margin:0;z-index:3}
.blk img{width:100%;display:block}
.blk b{position:absolute;left:0;top:-2.9mm;font-size:1.55mm;font-weight:600;letter-spacing:.12em;color:#B4352C;font-variant-numeric:tabular-nums}
/* 四端轴测 */
.axo{position:absolute;margin:0;width:19mm;height:13.4mm;z-index:3}
.axo figcaption{display:flex;align-items:baseline;gap:.9mm;font-size:1.24mm;letter-spacing:.04em;color:#16140F;line-height:1}
.axo figcaption i{font-style:normal;color:#B4352C;font-size:1.1mm}
.axo figcaption s{text-decoration:none;color:#8E887E;font-size:1mm;letter-spacing:.05em}
.axo svg{width:74%;height:9.6mm;display:block;margin:1.5mm auto 0;fill:none;stroke:#16140F;stroke-width:.28}
/* 竖排阶段 */
.vlab{position:absolute;writing-mode:vertical-rl;font-size:2.05mm;letter-spacing:.3em;color:#16140F;font-weight:500;line-height:1;z-index:4}
/* 注记 */
.note{position:absolute;z-index:4}
.note i{font-style:normal;font-size:1.5mm;color:#B4352C}
.note p{font-size:1.5mm;line-height:1.74;color:#3A362F;font-weight:300;margin-top:.9mm}
/* 索引 */
.idx{position:absolute;left:252mm;top:34mm;width:35mm;z-index:4}
.idx .i{display:flex;align-items:baseline;gap:1.2mm;padding:2.45mm 0;border-top:.14mm solid rgba(20,18,14,.26)}
.idx .i:last-child{border-bottom:.14mm solid rgba(20,18,14,.26)}
.idx span{font-size:1.05mm;color:#B4352C;width:2.4mm;flex:none;font-variant-numeric:tabular-nums}
.idx b{font-size:1.35mm;font-weight:500;color:#16140F;width:9mm;flex:none}
.idx s{text-decoration:none;font-size:1.16mm;color:#6B665E;letter-spacing:.02em}
/* 黑底说明 */
.blkbox{position:absolute;left:252mm;top:116mm;width:35mm;background:#16140F;padding:3mm 3.1mm 3.2mm;z-index:4}
.blkbox .vk{color:#8E887E;letter-spacing:.22em}
.blkbox p{font-size:1.42mm;line-height:1.72;color:#EFEBE2;font-weight:300;margin-top:1.7mm}
/* 尺寸标注 */
.dim{position:absolute;z-index:4;height:3mm}
.dim svg{width:100%;height:3mm;display:block;overflow:visible}
.dim em{position:absolute;left:50%;top:.35mm;transform:translateX(-50%);font-style:normal;
  font-size:1.1mm;letter-spacing:.14em;color:#5E5A52;background:#F7F6F2;padding:0 .8mm}
/* 页脚 */
.foot5{position:absolute;left:12mm;top:189mm;width:172mm;font-size:1.42mm;line-height:1.78;color:#5E5A52;font-weight:300}
'''
pathlib.Path('/root/evans-folio/frag/p5v7.css').write_text(css)

print('p5v7 rebuilt')
for b in blocks:
    print(f"  {b['n']:02d} x{b['x']:.0f} y{b['y']:.1f} w{b['w']} bottom{b['y']+b['h']:.1f}")
print('axo tops', [round(ay(cx + AXO_W) - 16.8, 1) for cx in AXO_X])