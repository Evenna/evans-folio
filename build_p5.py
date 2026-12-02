"""p5 手机端（图纸页 v3）：一天的时间轴（06→22 等分刻度）+ 阶梯式不等大硬边屏 + 虚线引出 + 竖排标签 + 轴测线稿"""
import pathlib

L = 0.297
AX, AY = 16.0, 192.0
AX_END = 205.0
W, H = 265.0, 186.0
MINI_MM_PER_H = (AX_END - AX) / 16.0          # 每小时多少 mm

def ax_y(x):
    return AY - L * (x - AX)

def hx(h):                                     # 时间 → x
    return AX + (h - 6.0) * MINI_MM_PER_H

def loc(x, y):
    return round(x - AX, 2), round(y - 13.0, 2)

PANELS = [
    dict(f='m_home.jpg',     w=42.0, t=8.25,  en='HOME',     zh='首页',   vlab='早安 · 一眼看懂今天'),
    dict(f='m_modules.jpg',  w=46.0, t=13.75, en='MODULES',  zh='功能',   vlab='白天 · 六件事摊开'),
    dict(f='m_timeline.jpg', w=48.0, t=20.17, en='TIMELINE', zh='时间线', vlab='夜里 · 回看这一天'),
]

for p in PANELS:
    p['h'] = p['w'] * 1948 / 900
    p['cx'] = hx(p['t'])
    p['left'] = p['cx'] - p['w'] / 2
    p['bottom'] = ax_y(p['cx']) - 4.0
    p['top'] = p['bottom'] - p['h']
    hh = int(p['t']); mm = round((p['t'] - hh) * 60)
    p['time'] = f'{hh:02d}:{mm:02d}'

# ---- 刻度 ----
ticks, labels = [], []
for h in range(6, 23):
    x = hx(h)
    gy = loc(x, ax_y(x))[1]
    major = (h % 2 == 0)
    ticks.append(f'<line x1="{x - AX:.1f}" y1="{gy:.1f}" x2="{x - AX:.1f}" y2="{gy + (4.4 if major else 2.4):.1f}" '
                 f'stroke="#16140F" stroke-width="{0.24 if major else 0.12}"/>')
    if major and h > 6:
        labels.append(f'<text x="{x - AX:.1f}" y="{gy + 8.4:.1f}" font-size="1.45" fill="#8E887E" '
                      f'text-anchor="middle" letter-spacing=".18">{h:02d}</text>')

leaders, dots, times = [], [], []
for p in PANELS:
    lx = p['cx'] - AX
    ly = ax_y(p['cx']) - 13
    leaders.append(f'<line x1="{lx:.1f}" y1="{p["bottom"] - 13:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" '
                   f'stroke="#16140F" stroke-width=".18" stroke-dasharray="1.1 .9"/>')
    dots.append(f'<rect x="{lx - 1.1:.1f}" y="{ly - 1.1:.1f}" width="2.2" height="2.2" fill="#B4352C"/>')
    tx, ty = lx + 1.4, ly + 4.6
    times.append(f'<text x="{tx:.1f}" y="{ty:.1f}" transform="rotate(-16.6 {tx:.1f} {ty:.1f})" font-size="1.9" '
                 f'fill="#16140F" letter-spacing=".1">{p["time"]}</text>')

axis_svg = f'''      <svg class="paxis" viewBox="0 0 {W} {H}" preserveAspectRatio="none">
        <line x1="0" y1="{AY - 13:.1f}" x2="{AX_END - AX}" y2="{ax_y(AX_END) - 13:.1f}" stroke="#16140F" stroke-width=".32"/>
        {' '.join(ticks)}
        {' '.join(labels)}
        {' '.join(leaders)}
        {' '.join(dots)}
        {' '.join(times)}
        <text x="1.9" y="152" transform="rotate(-90 1.9 152)" font-size="1.45" fill="#8E887E" letter-spacing=".3">DIMENSIONAL COORDINATE / 一天的时刻</text>
      </svg>'''

panel_html = []
for p in PANELS:
    lx, ly = loc(p['left'], p['top'])
    panel_html.append(f'      <figure class="plate" style="left:{lx:.1f}mm;top:{ly:.1f}mm;width:{p["w"]}mm">'
                      f'<img src="assets/{p["f"]}" alt=""></figure>')

vlabel_html = []
for i, p in enumerate(PANELS):
    if i == 2:                      # 第三块右侧没有空位，竖排标签移到左边
        vx, vy = loc(p['left'] - 6.2 - 3.2, p['top'] + p['h'] * 0.30)
        vlabel_html.append(f'      <div class="vlab" style="left:{vx:.1f}mm;top:{vy:.1f}mm">{p["vlab"]}</div>')
    else:
        vx, vy = loc(p['left'] + p['w'] + 6.2, p['top'] + p['h'] * 0.42)
        vlabel_html.append(f'      <div class="vlab" style="left:{vx:.1f}mm;top:{vy:.1f}mm">{p["vlab"]}</div>')

frag = f'''<!-- ============ 05 MOBILE ============ -->
<section class="page paper">
  <div class="p-grid"></div>
  <div class="p-edge"></div>
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>手机端 · 第二块屏</h2><div class="en">Mobile · Where The Judgment Is Read Back</div></div>
      <div class="no">05 / 08</div>
    </div>

    <div class="pstage">
{axis_svg}

{chr(10).join(panel_html)}

{chr(10).join(vlabel_html)}

      <div class="plead" style="left:0mm;top:23mm;width:64mm">
        <div class="vk">Second Screen / 第二块屏</div>
        <h3>屏幕不只一块</h3>
        <p>佩戴端负责<em>在场</em>——听、看、记；手机端负责<em>回看与授权</em>：把「它为什么这么判断」摊开给本人和家属，把二十台设备收在一只手上。</p>
        <p class="pnote">同一段记忆，两种距离。耳朵里的一句话，在手机上是可以翻查的证据。</p>
      </div>

      <div class="pmode" style="left:194mm;top:20mm;width:68mm">
        <div class="vk">Six Modules / 六个模块</div>
        <div class="mlist">
          <span><i>01</i>关系图谱<b>11 人 · 3 层</b></span>
          <span><i>02</i>日程管理<b>本周 3 项</b></span>
          <span><i>03</i>人生自传<b>5 章 · 62%</b></span>
          <span><i>04</i>智能守护<b>风险 1/5</b></span>
          <span><i>05</i>会议纪要<b>通话转写</b></span>
          <span><i>06</i>财务管家<b>2,840 元</b></span>
        </div>
        <div class="piso">
          <svg viewBox="0 0 60 62">
            <g fill="none" stroke="#16140F" stroke-width=".26">
              <path d="M14 8 L44 2 L44 46 L14 52 Z"/>
              <path d="M19 9 L39 4.7 L39 44.7 L19 49 Z" stroke-dasharray="1 .9" stroke-width=".2"/>
              <path d="M14 8 L8 4 M44 2 L38 -2 M44 46 L38 42 M14 52 L8 48" stroke-width=".16"/>
              <path d="M8 4 L38 -2 L38 42 L8 48 Z" stroke-dasharray="1.2 .9" stroke-width=".16"/>
            </g>
            <g fill="none" stroke="#B4352C" stroke-width=".18">
              <line x1="8" y1="6" x2="8" y2="52"/>
              <line x1="6" y1="6" x2="10" y2="6"/><line x1="6" y1="52" x2="10" y2="52"/>
              <text x="6" y="32" font-size="2.1" fill="#B4352C" transform="rotate(-90 6 32)">144 mm 屏高</text>
              <line x1="14" y1="55.5" x2="44" y2="49.5"/>
              <line x1="14" y1="53.5" x2="14" y2="57.5"/><line x1="44" y1="47.5" x2="44" y2="51.5"/>
              <text x="23" y="59" font-size="2.1" fill="#B4352C" letter-spacing=".06">68 mm 屏宽</text>
            </g>
            <text x="47" y="14" font-size="1.8" fill="#8E887E" letter-spacing=".16">AXONOMETRIC</text>
            <text x="47" y="17.4" font-size="1.8" fill="#8E887E" letter-spacing=".16">屏体尺寸</text>
          </svg>
        </div>
        <div class="pstat">
          <div><b>5</b><span>标签页</span></div>
          <div><b>20</b><span>联网设备</span></div>
          <div><b>8</b><span>今日事件</span></div>
        </div>
      </div>

      <div class="pmini" style="left:194mm;top:147mm">
        <div class="vk">One Hand / 一手可看</div>
        <figure class="mc1"><img src="assets/m_c_story.jpg" alt=""></figure>
        <figure class="mc2"><img src="assets/m_c_guard.jpg" alt=""></figure>
        <figure class="mph"><img src="assets/m_profile.jpg" alt=""></figure>
      </div>
    </div>
  </div>
  <div class="foot"><span>EVANS · 手机端 · 手机端界面与功能</span><span>SCALE 1:1 · 05</span></div>
</section>'''

pathlib.Path('/root/evans-folio/frag/page5_v2.html').write_text(frag)
print('frag', len(frag))
for p in PANELS:
    print(p['time'], 'cx', round(p['cx'],1), 'w', p['w'], 'L', round(p['left'],1), 'R', round(p['left']+p['w'],1),
          'top', round(p['top'],1), 'bottom', round(p['bottom'],1), 'h', round(p['h'],1))