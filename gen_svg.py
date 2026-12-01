import math, os

OUT = "/root/evans-folio/frag"
os.makedirs(OUT, exist_ok=True)

RED = "#FF3A2E"

def polar(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)

def anchor(deg):
    c = math.cos(math.radians(deg))
    if c > 0.25: return "start"
    if c < -0.25: return "end"
    return "middle"

# ---------------------------------------------------------------- P3 七层认知环
def layers_svg():
    W = 620; H = 560; cx = 310; cy = 280
    radii = [64, 90, 116, 142, 168, 194, 220]
    names = [("感知层","PERCEPTION "),("融合层","FUSION"),("记忆层","MEMORY"),("认知层","COGNITION"),
             ("决策层","DECISION"),("调度层","DISPATCH"),("执行层","EXECUTION")]
    s = [f'<svg class="ring" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    # 外圈刻度
    for i in range(96):
        d = i * 3.75
        long_ = (i % 8 == 0)
        x1, y1 = polar(cx, cy, 244 if long_ else 240, d)
        x2, y2 = polar(cx, cy, 236 if long_ else 238, d)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="{0.9 if long_ else 0.5}" opacity="{0.45 if long_ else 0.18}"/>')
    # 七层同心环
    for i, r in enumerate(radii):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="0.7" opacity="{0.10 + i*0.028:.2f}"/>')
    # 45° 十字参考线
    for d in (0, 45, 90, 135, 180, 225, 270, 315):
        x1, y1 = polar(cx, cy, 30, d); x2, y2 = polar(cx, cy, 232, d)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="0.4" opacity="0.07"/>')
    # 七根辐条 + 红点 + 标签（角度 168 → -48，均匀分布）
    angles = [172, 140, 108, 76, 44, 12, -20]
    for i, (a, r) in enumerate(zip(angles, radii)):
        x1, y1 = polar(cx, cy, 26, a)
        x2, y2 = polar(cx, cy, r, a)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RED}" stroke-width="0.8" opacity="0.55"/>')
        # 该层环上一段加亮的弧
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{RED}" stroke-width="1.6" opacity="0.55" '
                 f'stroke-dasharray="{2*math.pi*r*0.10:.1f} {2*math.pi*r:.1f}" transform="rotate({-a} {cx} {cy})"/>')
        s.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.6" fill="{RED}"/>')
        lx, ly = polar(cx, cy, r + 13, a)
        an = anchor(a)
        nm, en = names[i]
        s.append(f'<text x="{lx:.1f}" y="{ly-1:.1f}" fill="#EDEBE8" font-size="14" font-weight="500" text-anchor="{an}" opacity="0.95">{nm}</text>')
        s.append(f'<text x="{lx:.1f}" y="{ly+9:.1f}" fill="#6B6763" font-size="8.6" letter-spacing="1.1" text-anchor="{an}">0{i+1} / {en}</text>')
    # 中心
    s.append(f'<circle cx="{cx}" cy="{cy}" r="17" fill="#0B0B0B" stroke="{RED}" stroke-width="1"/>')
    s.append(f'<text x="{cx}" y="{cy+2.4}" fill="#EDEBE8" font-size="11" text-anchor="middle" letter-spacing="1.2">EVANS</text>')
    s.append('</svg>')
    return "\n".join(s)

# ---------------------------------------------------------------- P2 五发现雷达
def findings_svg():
    W = 460; H = 400; cx = 230; cy = 205
    items = [("记不住", "每次都要重讲我是谁", 118), ("爱打扰", "主动与被打扰只差一步", 96),
             ("不敢托付", "隐私边界无法协商", 108), ("代际差异", "主动性偏好差 20 岁", 84),
             ("叙事缺口", "没人替她讲完这一生", 100)]
    s = [f'<svg class="radar" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">']
    for r in (44, 74, 104, 134):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="0.6" opacity="{0.16 - r*0.0006:.3f}"/>')
    angles = [126, 190, 254, 318, 54]
    n = len(items)
    # 五边形连线
    pts = [polar(cx, cy, 134, a) for a in angles]
    d = " ".join(f"{'M' if i==0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts)) + " Z"
    s.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="0.8" opacity="0.28"/>')
    for i, a in enumerate(angles):
        x0, y0 = polar(cx, cy, 0, a); x2, y2 = polar(cx, cy, 150, a)
        s.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="0.5" opacity="0.13"/>')
        nm, note, rr = items[i]
        nx, ny = polar(cx, cy, 134, a)
        s.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="3.4" fill="{RED}"/>')
        s.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="8" fill="none" stroke="{RED}" stroke-width="0.7" opacity="0.35"/>')
        lx, ly = polar(cx, cy, 160, a)
        an = anchor(a)
        s.append(f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#EDEBE8" font-size="19" text-anchor="{an}">{nm}</text>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="21" fill="#0B0B0B" stroke="#fff" stroke-width="0.8" opacity="0.9"/>')
    s.append(f'<text x="{cx}" y="{cy-1}" fill="#EDEBE8" font-size="17" text-anchor="middle" font-weight="500">8</text>')
    s.append(f'<text x="{cx}" y="{cy+9}" fill="#6B6763" font-size="9.5" text-anchor="middle" letter-spacing="1">深访</text>')
    s.append('</svg>')
    return "\n".join(s)

open(os.path.join(OUT, "svg_layers.html"), "w").write(layers_svg())
open(os.path.join(OUT, "svg_findings.html"), "w").write(findings_svg())
print("ok", os.path.getsize(os.path.join(OUT, "svg_layers.html")), os.path.getsize(os.path.join(OUT, "svg_findings.html")))