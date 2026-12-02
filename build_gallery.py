# -*- coding: utf-8 -*-
"""生成 11 块 iPhone 尺寸的 UI 屏（390×844），供截屏放进作品集。"""
import pathlib

CSS = """
*{margin:0;padding:0;box-sizing:border-box;-webkit-font-smoothing:antialiased}
:root{
 --bg:#000;--card:#1C1C1E;--card2:#2C2C2E;--sep:rgba(84,84,88,.5);
 --t1:#fff;--t2:rgba(235,235,245,.6);--t3:rgba(235,235,245,.34);
 --acc:#C0553F;--green:#30D158;--amber:#FF9F0A;
}
body{background:#000;font-family:-apple-system,"SF Pro Text","Helvetica Neue","Noto Sans CJK SC","PingFang SC",sans-serif;color:var(--t1)}
.screen{position:relative;width:390px;height:844px;overflow:hidden;background:var(--bg);float:left}
.status{position:absolute;top:0;left:0;right:0;height:54px;display:flex;align-items:center;justify-content:space-between;padding:0 28px;font-size:15px;font-weight:600;letter-spacing:.2px;z-index:5}
.status .ic{display:flex;gap:5px;align-items:center}
.bar{width:17px;height:11px;border:1.2px solid rgba(255,255,255,.9);border-radius:3px;position:relative}
.bar:after{content:"";position:absolute;left:1.4px;top:1.4px;bottom:1.4px;width:10px;background:#fff;border-radius:1.5px}
.dots{display:flex;gap:2px;align-items:flex-end}
.dots i{display:block;width:3px;background:#fff;border-radius:1px}
.nav{position:absolute;top:54px;left:0;right:0;height:52px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;z-index:4}
.nav h1{font-size:30px;font-weight:700;letter-spacing:-.6px}
.nav .r{font-size:15px;color:var(--acc)}
.back{font-size:22px;color:var(--acc);line-height:1}
.body{position:absolute;top:106px;left:0;right:0;bottom:0;padding:2px 18px 0}
.body.notab{bottom:20px}
.card{background:var(--card);border-radius:16px;padding:16px;margin-bottom:10px}
.rowlist{background:var(--card);border-radius:16px;overflow:hidden}
.row{display:flex;align-items:center;gap:12px;padding:13px 16px;border-top:1px solid var(--sep)}
.row:first-child{border-top:0}
.row .k{flex:1;font-size:16px;letter-spacing:-.2px}
.row .v{font-size:15px;color:var(--t2)}
.row .sub{font-size:13px;color:var(--t3);margin-top:2px}
.h2{font-size:13px;letter-spacing:.3px;color:var(--t2);margin:16px 4px 8px;text-transform:uppercase}
.big{font-size:52px;font-weight:700;letter-spacing:-2px;line-height:1}
.unit{font-size:15px;color:var(--t2);margin-left:4px;font-weight:500}
.m3{display:flex;gap:0;margin-top:4px}
.m3>div{flex:1;position:relative}
.m3>div+div{padding-left:14px}
.m3>div+div:before{content:"";position:absolute;left:0;top:6px;bottom:6px;width:1px;background:var(--sep)}
.m3 b{display:block;font-size:26px;font-weight:600;letter-spacing:-.8px}
.m3 span{display:block;font-size:12px;color:var(--t3);margin-top:6px;letter-spacing:.4px}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--t2);background:var(--card2);border-radius:100px;padding:5px 10px}
.dot{width:6px;height:6px;border-radius:3px;background:var(--green)}
.dot.r{background:var(--acc)}
.dot.a{background:var(--amber)}
.tabs{position:absolute;bottom:0;left:0;right:0;height:84px;display:flex;padding:10px 8px 26px;background:rgba(0,0,0,.86);border-top:1px solid var(--sep);backdrop-filter:saturate(1.6) blur(14px)}
.tabs div{flex:1;text-align:center;font-size:10px;color:var(--t3);letter-spacing:.2px}
.tabs div b{display:block;height:26px;margin-bottom:2px;font-size:0}
.tabs div.on{color:var(--acc)}
.tabs svg{width:24px;height:24px;stroke:currentColor;fill:none;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.tile{background:var(--card);border-radius:18px;padding:16px;height:104px;display:flex;flex-direction:column;justify-content:space-between}
.tile svg{width:26px;height:26px;stroke:var(--acc);fill:none;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.tile b{font-size:17px;font-weight:600;letter-spacing:-.3px}
.tile span{font-size:12px;color:var(--t3)}
.prog{height:3px;background:var(--card2);border-radius:2px;overflow:hidden;margin-top:9px}
.prog i{display:block;height:100%;background:var(--acc);border-radius:2px}
.day{display:flex;gap:6px;margin:2px 0 14px}
.day div{flex:1;text-align:center;font-size:11px;color:var(--t3);padding:7px 0 6px;border-radius:12px}
.day div b{display:block;font-size:16px;color:var(--t1);font-weight:600;margin-top:4px}
.day div.on{background:var(--acc);color:rgba(255,255,255,.75)}
.day div.on b{color:#fff}
.tl{position:relative;padding-left:24px}
.tl:before{content:"";position:absolute;left:5px;top:8px;bottom:8px;width:1px;background:var(--sep)}
.tl .e{position:relative;padding:0 0 20px}
.tl .e:before{content:"";position:absolute;left:-23px;top:6px;width:7px;height:7px;border-radius:4px;background:var(--acc)}
.tl .t{font-size:12px;color:var(--t3);letter-spacing:.4px}
.tl .x{font-size:15px;margin-top:4px;letter-spacing:-.2px}
.tl .s{font-size:13px;color:var(--t2);margin-top:3px}
.bal{font-size:40px;font-weight:700;letter-spacing:-1.4px}
.cat{display:flex;align-items:center;gap:10px;margin-top:14px;font-size:14px}
.cat .n{width:64px;color:var(--t2)}
.cat .b{flex:1;height:6px;background:var(--card2);border-radius:3px;overflow:hidden}
.cat .b i{display:block;height:100%;background:var(--acc);opacity:.9}
.cat .p{width:64px;text-align:right;color:var(--t2);font-variant-numeric:tabular-nums}
"""

ICON = {
 'graph':'<circle cx="12" cy="12" r="3"/><circle cx="4.5" cy="6" r="2"/><circle cx="19.5" cy="6" r="2"/><circle cx="4.5" cy="18" r="2"/><circle cx="19.5" cy="18" r="2"/><path d="M6.3 7.2 9.4 10M17.7 7.2 14.6 10M6.3 16.8 9.4 14M17.7 16.8 14.6 14"/>',
 'cal':'<rect x="3.5" y="5" width="17" height="15" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 'book':'<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H19v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M8 8h6M8 12h5"/>',
 'shield':'<path d="M12 3.5 19 6v6c0 4-3 6.6-7 8-4-1.4-7-4-7-8V6z"/><path d="M9.2 11.8 11.4 14l4-4.4"/>',
 'mic':'<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3"/>',
 'wallet':'<rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10h13a2 2 0 0 1 0 4H3"/>',
 'home':'<path d="M4 10.5 12 4l8 6.5V20a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1z"/><path d="M9.5 21v-6h5v6"/>',
 'clock':'<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 'chip':'<rect x="7" y="7" width="10" height="10" rx="2.5"/><path d="M11 3v4M13 3v4M11 17v4M13 17v4M3 11h4M3 13h4M17 11h4M17 13h4"/>',
 'user':'<circle cx="12" cy="8" r="3.6"/><path d="M4.8 20c1-3.6 3.8-5.4 7.2-5.4s6.2 1.8 7.2 5.4"/>',
}

def status():
    return ('<div class="status"><span>9:41</span><span class="ic">'
            '<span class="dots"><i style="height:4px"></i><i style="height:6px"></i><i style="height:8px"></i><i style="height:10px"></i></span>'
            '<span style="display:inline-block;width:16px;height:11px;border:1.2px solid #fff;border-radius:3px"></span>'
            '<span class="bar"></span></span></div>')

def nav(title, back=True, right=""):
    l = '<span class="back">‹</span>' if back else '<span style="width:10px"></span>'
    return f'<div class="nav">{l}<h1>{title}</h1><span class="r">{right}</span></div>'

def tabs(active=0):
    items=[('home','首页'),('graph','功能'),('clock','时间线'),('chip','设备'),('user','我的')]
    out='<div class="tabs">'
    for i,(ic,label) in enumerate(items):
        out+=f'<div class="{"on" if i==active else ""}"><b><svg viewBox="0 0 24 24">{ICON[ic]}</svg></b>{label}</div>'
    return out+'</div>'

def row(k, v="", sub="", right=""):
    s=f'<div class="sub">{sub}</div>' if sub else ''
    r=f'<span class="v">{right}</span>' if right else (f'<span class="v">{v}</span>' if v else '')
    return f'<div class="row"><div class="k">{k}{s}</div>{r}</div>'

def graph_svg():
    """小关系图：中心 + 2 层"""
    import math
    cx,cy=160,150; R=[0,62,118]; nodes=[('建',0,0,18,'me'),('明',1,200,15,'fam'),('芬',1,320,15,'fam'),
      ('晓琳',2,40,13,'fri'),('王叔',2,150,13,'fri'),('护士李',2,265,13,'med')]
    s=f'<svg viewBox="0 0 320 300" style="width:100%;height:auto;display:block">'
    for n,ring,ang,r,t in nodes:
        rad=math.radians(ang-90); x=cx+R[ring]*math.cos(rad); y=cy+R[ring]*math.sin(rad)
        col='#C0553F' if t in('me','fam') else ('#8E8E93')
        s+=f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{col}" stroke-width="1" opacity=".45"/>'
    for n,ring,ang,r,t in nodes:
        rad=math.radians(ang-90); x=cx+R[ring]*math.cos(rad); y=cy+R[ring]*math.sin(rad)
        fill='#C0553F' if t=='me' else ('#2C2C2E' if t!='med' else 'none')
        stroke='#C0553F' if t=='me' else ('#8E8E93' if t=='med' else '#3A3A3C')
        dash='stroke-dasharray="3 3"' if t=='med' else ''
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.2" {dash}/>'
        s+=f'<text x="{x:.0f}" y="{y+5:.0f}" text-anchor="middle" font-size="12" fill="#fff">{n}</text>'
        dy = r+16 if y<cy else -r-8
        s+=f'<text x="{x:.0f}" y="{y+dy:.0f}" text-anchor="middle" font-size="10" fill="rgba(235,235,245,.45)">{n}</text>'
    return s+'</svg>'

screens = []

# 01 首页
screens.append(f'''<div class="screen" id="s1">{status()}
<div class="nav" ><div><div style="font-size:13px;color:var(--t2);letter-spacing:.2px">星期三 · 12 月 2 日</div>
<h1 style="margin-top:4px">上午好，李建国</h1></div><span class="pill"><span class="dot"></span>运行中</span></div>
<div class="body">
  <div class="card" style="padding:18px 16px 14px">
    <div style="font-size:13px;color:var(--t3);letter-spacing:.4px">今日概览</div>
    <div class="m3" style="margin-top:12px">
      <div><b>3,421</b><span>步</span></div>
      <div><b>7.5</b><span>睡眠 · 小时</span></div>
      <div><b>72</b><span>心率 · bpm</span></div>
    </div>
  </div>
  <div class="card" style="display:flex;gap:12px;align-items:center;padding:14px 16px">
    <svg viewBox="0 0 24 24" style="width:26px;height:26px;stroke:var(--acc);fill:none;stroke-width:1.5"><rect x="2.5" y="6" width="19" height="13" rx="3"/><circle cx="12" cy="12.5" r="3.4"/></svg>
    <div style="flex:1"><div style="font-size:15px">客厅 · 光线充足</div><div style="font-size:13px;color:var(--t3);margin-top:3px">刚才 09:12 · 状态平稳</div></div>
  </div>
  <div class="h2">今日待办</div>
  <div class="rowlist">{row("12:30 服药","","两粒 · 降压药","待提醒")}{row("15:00 社区医生上门","","复诊 · 量血压","")}{row("19:00 女儿视频","","例行的周二通话","")}</div>
  <div class="h2">近期记忆</div>
  <div class="rowlist">{row("他说想再去一次颐和园","","10 月 28 日 · 来自对话")}</div>
</div>{tabs(0)}</div>''')

# 02 功能
tiles=[('graph','关系图谱','11 人 · 3 层'),('cal','日程管理','本周 3 项'),('book','人生自传','5 章 · 62%'),
       ('shield','智能守护','风险 1 / 5'),('mic','会议纪要','通话转写'),('wallet','财务管家','2,840 元')]
t=''.join(f'<div class="tile"><svg viewBox="0 0 24 24">{ICON[i]}</svg><div><b>{n}</b><div style="font-size:12px;color:var(--t3);margin-top:3px">{s}</div></div></div>' for i,n,s in tiles)
screens.append(f'''<div class="screen" id="s2">{status()}{nav("功能",False)}
<div class="body"><div class="grid2">{t}</div>
<div class="h2">设备</div><div class="rowlist">{row("20 台设备在线","","9 台家居 · 6 台医疗 · 5 台随身")}</div></div>{tabs(1)}</div>''')

# 03 关系图谱
screens.append(f'''<div class="screen" id="s3">{status()}{nav("关系图谱")}
<div class="body notab">
  <div class="card" style="padding:8px 8px 4px">{graph_svg()}</div>
  <div style="display:flex;gap:14px;font-size:12px;color:var(--t3);margin:4px 4px 12px">
    <span><span class="dot" style="background:var(--acc)"></span> 家人 4</span>
    <span><span class="dot" style="background:#8E8E93"></span> 朋友 5</span>
    <span><span class="dot" style="background:#000;border:1px dashed #8E8E93"></span> 医护 2</span></div>
  <div class="rowlist">{row("李明 · 儿子","","每周 3 次通话 · 最近 2 天前")}{row("王淑芬 · 老伴","","同住 · 共同记忆 128 条")}</div>
</div></div>''')

# 04 日程
days=[('一','1'),('二','2'),('三','3'),('四','4'),('五','5')]
dd=''.join(f'<div class="{"on" if d[1]=="3" else ""}">{d[0]}<b>{d[1]}</b></div>' for d in days)
screens.append(f'''<div class="screen" id="s4">{status()}{nav("日程",True,"＋")}
<div class="body notab"><div class="day">{dd}</div>
<div class="rowlist">{row("08:15 早餐与服药","","已提醒 · 8 分钟后确认","已到")}{row("10:30 楼下散步","","天气 晴 · 12℃","")}{row("15:00 社区医生","","复诊 · 量血压","")}{row("19:00 女儿视频","","例行的周二通话","")}</div>
<div class="h2">本周合计</div><div class="card"><div class="m3"><div><b>3</b><span>待办</span></div><div><b>2</b><span>已完成</span></div><div><b>1</b><span>家属代约</span></div></div></div>
</div></div>''')

# 05 自传
ch=[('01 童年 · 保定','12 篇',100),('02 求学 · 清华','9 篇',100),('03 教书 · 三十年','14 篇',80),('04 退休 · 现在','6 篇',25)]
cr=''.join(f'<div class="row"><div class="k">{n}<div class="prog"><i style="width:{p}%"></i></div></div><span class="v">{c}</span></div>' for n,c,p in ch)
screens.append(f'''<div class="screen" id="s5">{status()}{nav("人生自传")}
<div class="body notab">
 <div class="card" style="padding:22px 18px"><div style="font-size:12px;letter-spacing:.4px;color:var(--t3)">正在整理</div>
 <div style="font-size:26px;font-weight:600;letter-spacing:-.6px;margin-top:8px">李建国的六十年</div>
 <div style="font-size:13px;color:var(--t2);margin-top:6px">41 篇 · 已生成 5 章 · 62%</div>
 <div class="prog" style="margin-top:14px;height:4px"><i style="width:62%"></i></div></div>
 <div class="h2">章节</div><div class="rowlist">{cr}</div>
</div></div>''')

# 06 守护
screens.append(f'''<div class="screen" id="s6">{status()}{nav("智能守护")}
<div class="body notab">
 <div class="card" style="display:flex;align-items:center;gap:18px">
  <svg viewBox="0 0 100 100" style="width:78px;height:78px">
   <circle cx="50" cy="50" r="40" fill="none" stroke="#2C2C2E" stroke-width="9"/>
   <circle cx="50" cy="50" r="40" fill="none" stroke="#C0553F" stroke-width="9" stroke-linecap="round" stroke-dasharray="50 251" transform="rotate(-90 50 50)"/>
   <text x="50" y="50" text-anchor="middle" font-size="22" font-weight="700" fill="#fff" dy="6">1</text>
  </svg>
  <div><div style="font-size:17px">风险等级 1 / 5</div><div style="font-size:13px;color:var(--t3);margin-top:6px">近 7 天无异常通话<br>2 次陌生号码已被拦截</div></div>
 </div>
 <div class="h2">最近记录</div>
 <div class="rowlist">{row("可疑来电已拦截","","今天 11:04 · 标记 14 次推销")}{row("深夜未归提醒","","昨天 23:40 · 已由家属确认")}{row("用药未确认","","昨天 12:35 · 已补提醒")}</div>
</div></div>''')

# 07 纪要
screens.append(f'''<div class="screen" id="s7">{status()}{nav("会议纪要")}
<div class="body notab">
 <div class="card"><div style="font-size:12px;letter-spacing:.4px;color:var(--t3)">今天 14:20 · 与女儿通话 12 分钟</div>
 <div style="font-size:15px;line-height:1.65;margin-top:10px">女儿周末回来吃饭；下周三体检要空腹；外孙的钢琴比赛在 12 月 14 日。</div></div>
 <div class="h2">转写</div>
 <div class="rowlist">{row("“爸，周末我回去做饭。”","","14:22 · 女儿")}{row("“体检是周三早上，别吃早饭。”","","14:26 · 女儿")}{row("“知道，我记着。”","","14:26 · 本人")}</div>
</div></div>''')

# 08 财务
screens.append(f'''<div class="screen" id="s8">{status()}{nav("财务管家")}
<div class="body notab">
 <div class="card"><div style="font-size:12px;letter-spacing:.4px;color:var(--t3)">本月结余</div>
 <div class="bal" style="margin-top:8px">2,840<span class="unit">元</span></div>
 <div style="font-size:13px;color:var(--t3);margin-top:8px">收入 6,200 · 支出 3,360</div>
 <div class="cat"><span class="n">餐饮</span><span class="b"><i style="width:62%"></i></span><span class="p">1,240</span></div>
 <div class="cat"><span class="n">医疗</span><span class="b"><i style="width:34%"></i></span><span class="p">680</span></div>
 <div class="cat"><span class="n">其他</span><span class="b"><i style="width:72%"></i></span><span class="p">1,440</span></div></div>
 <div class="h2">最近</div><div class="rowlist">{row("社区医院 · 挂号","","今天 08:40","- 12")}{row("超市 · 生鲜","","昨天 17:10","- 86")}</div>
</div></div>''')

# 09 时间线
ev=[("08:15","起床 · 卧室","心率 68 · 睡眠 7.5 小时"),("10:30","下楼散步 · 小区","步数 1,860 · 遇到王叔"),
    ("13:45","午睡 · 客厅","光线充足 · 无人交谈"),("19:00","与女儿视频","12 分钟 · 已转写为纪要")]
tl=''.join(f'<div class="e"><div class="t">{t}</div><div class="x">{x}</div><div class="s">{d}</div></div>' for t,x,d in ev)
screens.append(f'''<div class="screen" id="s9">{status()}{nav("时间线",True,"今天")}
<div class="body notab"><div class="tl">{tl}</div></div>{tabs(2)}</div>''')

# 10 设备
screens.append(f'''<div class="screen" id="s10">{status()}{nav("设备")}
<div class="body notab">
 <div class="card"><div class="m3"><div><b>20</b><span>在线</span></div><div><b>3</b><span>分组</span></div><div><b>0</b><span>离线</span></div></div></div>
 <div class="h2">随身</div><div class="rowlist">{row("Evans 佩戴端","","电量 68% · 已连接")}{row("手表","","电量 42% · 已连接")}</div>
 <div class="h2">家居</div><div class="rowlist">{row("客厅灯 · 温湿度","","自动 · 22.4℃")}{row("门磁 · 卧室","","正常")}</div>
 <div class="h2">医疗</div><div class="rowlist">{row("血压计","","今天 08:40 已同步")}</div>
</div>{tabs(3)}</div>''')

# 11 我的
screens.append(f'''<div class="screen" id="s11">{status()}{nav("我的",False)}
<div class="body notab">
 <div class="card" style="display:flex;gap:14px;align-items:center;padding:18px 16px">
  <div style="width:56px;height:56px;border-radius:28px;background:var(--card2);display:flex;align-items:center;justify-content:center;font-size:22px">建</div>
  <div><div style="font-size:19px;font-weight:600">李建国</div><div style="font-size:13px;color:var(--t3);margin-top:4px">68 岁 · 退休教师 · 与老伴同住</div></div>
 </div>
 <div class="rowlist">{row("家属与授权","","2 人 · 女儿、儿子")}{row("隐私与数据","","全部留在家里")}{row("语音与方言","","普通话 · 慢速")}{row("提醒音量","","偏大")}{row("关于 Evans","","版本 1.2.0")}</div>
</div>{tabs(4)}</div>''')

html = f"""<!doctype html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=390, initial-scale=1"><style>{CSS}</style></head>
<body>{''.join(screens)}</body></html>"""
out = pathlib.Path('/root/evans-folio/src/evans-companion/static/mobile/gallery.html')
out.write_text(html, encoding='utf-8')
print('written', out, len(html))