# -*- coding: utf-8 -*-
"""Evans 手机端 11 屏 · v7：单一柔光 / 半透明开窗 / 超大标题·极小正文 / 等宽数字 / 细线图标。
   产出 src/evans-companion/static/mobile/gallery7.html（不动真 App 的 mobile.css）"""
import pathlib

CSS = r"""
*{margin:0;padding:0;box-sizing:border-box;-webkit-font-smoothing:antialiased}
:root{
 --bg:#121110; --ink:#F4EFE7; --dim:rgba(244,239,231,.56); --dd:rgba(244,239,231,.33);
 --line:rgba(255,255,255,.075); --win:rgba(255,255,255,.045); --winb:rgba(255,255,255,.085);
 --acc:#A8442A;
}
body{background:#0B0A09}
.screen{position:relative;width:390px;height:844px;overflow:hidden;float:left;
 background:#121110;color:var(--ink);
 font-family:"Noto Sans CJK SC","Helvetica Neue",Helvetica,Arial,sans-serif}
/* 唯一光源：上方一片低饱和暖赭光雾，越往下越暗 */
.screen:before{content:"";position:absolute;left:-30%;top:-22%;width:160%;height:78%;pointer-events:none;
 background:radial-gradient(50% 50% at 50% 50%, rgba(196,96,54,.30), rgba(196,96,54,.10) 46%, rgba(196,96,54,0) 74%)}
.screen:after{content:"";position:absolute;inset:0;pointer-events:none;
 background:linear-gradient(180deg, rgba(255,255,255,.035), rgba(255,255,255,0) 38%, rgba(0,0,0,.18) 100%)}
.num{font-family:"DejaVu Sans Mono",monospace;font-variant-numeric:tabular-nums;letter-spacing:-.055em;font-weight:400}
.status{position:relative;z-index:3;height:54px;display:flex;align-items:center;justify-content:space-between;
 padding:0 26px;font-size:13px;letter-spacing:.02em;color:rgba(244,239,231,.86)}
.status .ic{display:flex;align-items:center;gap:6px}
.status svg{stroke:rgba(244,239,231,.8);stroke-width:1.2;fill:none;stroke-linecap:round}
.wrap{position:absolute;z-index:2;top:92px;left:0;right:0;bottom:0;padding:0 26px}
.wrap.notab{bottom:26px}
.kick{font-size:9.5px;letter-spacing:.24em;color:var(--dd);text-transform:uppercase}
h1{font-size:31px;font-weight:500;line-height:1.24;letter-spacing:-.01em;margin-top:14px}
h1 .num{font-size:56px;line-height:.9;letter-spacing:-.06em}
h1 em{font-style:normal;color:var(--acc)}
.lede{font-size:12.5px;line-height:1.85;color:var(--dim);font-weight:300;margin-top:14px;max-width:300px}
.hero{margin-top:26px}
.hero .n{font-size:104px;line-height:.82;letter-spacing:-.07em}
.hero .u{display:inline-block;font-size:11px;letter-spacing:.18em;color:var(--dd);margin-left:10px;transform:translateY(-14px)}
.hr{height:1px;background:var(--line);margin:22px 0 0}
.rows{margin-top:2px}
.row{display:flex;align-items:baseline;gap:10px;padding:13px 0 12px;border-top:1px solid var(--line)}
.rows .row:first-child{border-top:0}
.row .t{font-family:"DejaVu Sans Mono",monospace;font-size:11px;color:var(--dd);letter-spacing:-.02em;width:38px;flex:none}
.row .k{flex:1;font-size:13.5px;font-weight:400;line-height:1.35}
.row .k s{display:block;text-decoration:none;font-size:10.5px;color:var(--dd);margin-top:3px;letter-spacing:.02em}
.row .v{font-size:10.5px;color:var(--dd);letter-spacing:.04em;white-space:nowrap}
.row .v.on{color:var(--ink)}
.grp{font-size:9px;letter-spacing:.26em;color:var(--dd);margin:24px 0 2px}
.tabs{position:absolute;z-index:3;left:0;right:0;bottom:0;height:76px;display:flex;
 padding:11px 14px 0;border-top:1px solid var(--line)}
.tabs div{flex:1;text-align:center;font-size:8.5px;letter-spacing:.14em;color:rgba(244,239,231,.30)}
.tabs div b{display:block;height:24px;margin-bottom:7px}
.tabs div.on{color:rgba(244,239,231,.92)}
.tabs svg{width:21px;height:21px;stroke:currentColor;stroke-width:1.2;fill:none;stroke-linecap:round;stroke-linejoin:round}
.tile{display:flex;align-items:center;gap:14px;padding:13px 0;border-top:1px solid var(--line)}
.tile svg{width:19px;height:19px;stroke:rgba(244,239,231,.72);stroke-width:1.2;fill:none;stroke-linecap:round;stroke-linejoin:round;flex:none}
.tile .k{flex:1;font-size:14px}
.tile .k s{display:block;text-decoration:none;font-size:10px;color:var(--dd);margin-top:4px;letter-spacing:.03em}
.tile .v{font-family:"DejaVu Sans Mono",monospace;font-size:10.5px;color:var(--dd)}
.win{background:var(--win);border:1px solid var(--winb);border-radius:12px}
.tl{position:relative;margin-top:26px;padding-left:22px}
.tl:before{content:"";position:absolute;left:4px;top:5px;bottom:6px;width:1px;background:var(--line)}
.tl .e{position:relative;padding:0 0 22px}
.tl .e:before{content:"";position:absolute;left:-21.5px;top:5px;width:5px;height:5px;border-radius:50%;background:rgba(244,239,231,.45)}
.tl .e.acc:before{background:var(--acc);box-shadow:none}
.tl .t{font-family:"DejaVu Sans Mono",monospace;font-size:10.5px;color:var(--dd);letter-spacing:-.02em}
.tl .x{font-size:13.5px;margin-top:5px}
.tl .s{font-size:10.5px;color:var(--dim);margin-top:3px}
.chap{display:flex;align-items:baseline;gap:12px;padding:12px 0;border-top:1px solid var(--line)}
.chap .i{font-family:"DejaVu Sans Mono",monospace;font-size:10px;color:var(--dd);width:16px}
.chap .k{flex:1;font-size:13px}
.chap .k s{display:block;text-decoration:none;height:1px;background:var(--line);margin-top:9px;position:relative}
.chap .k s i{position:absolute;left:0;top:0;height:1px;background:var(--acc);display:block}
.chap .v{font-family:"DejaVu Sans Mono",monospace;font-size:10px;color:var(--dd)}
.bars{display:flex;align-items:flex-end;gap:10px;height:76px;margin-top:26px}
.bars div{flex:1;background:linear-gradient(180deg,rgba(244,239,231,.20),rgba(244,239,231,.05));width:100%}
.bars div.on{background:linear-gradient(180deg,rgba(168,68,42,.85),rgba(168,68,42,.25))}
.bars .lab{display:block}
.quote{font-size:13px;line-height:1.6;color:rgba(244,239,231,.86)}
.quote s{text-decoration:none;display:block;font-size:9.5px;color:var(--dd);margin-top:5px;letter-spacing:.06em}
.auth{display:flex;gap:6px;margin-top:22px}
.auth div{flex:1;text-align:center;font-size:8.5px;letter-spacing:.1em;color:var(--dd)}
.auth div b{display:block;height:26px;border:1px solid var(--winb);border-radius:3px;margin-bottom:7px}
.auth div.on b{background:rgba(168,68,42,.45);border-color:rgba(168,68,42,.8)}
.foot{position:absolute;left:26px;right:26px;bottom:104px;font-size:10px;color:rgba(244,239,231,.30);letter-spacing:.02em}
"""

ICON = {
 'home':'<path d="M4 10.6 12 4.2l8 6.4V19a1.4 1.4 0 0 1-1.4 1.4H5.4A1.4 1.4 0 0 1 4 19z"/><path d="M9.6 20.4v-6h4.8v6"/>',
 'grid':'<rect x="3.6" y="3.6" width="7" height="7" rx="1"/><rect x="13.4" y="3.6" width="7" height="7" rx="1"/><rect x="3.6" y="13.4" width="7" height="7" rx="1"/><rect x="13.4" y="13.4" width="7" height="7" rx="1"/>',
 'clock':'<circle cx="12" cy="12" r="8.4"/><path d="M12 7.4V12l3.2 2.1"/>',
 'chip':'<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M11 3.2v3.8M13 3.2v3.8M11 17v3.8M13 17v3.8M3.2 11h3.8M3.2 13h3.8M17 11h3.8M17 13h3.8"/>',
 'user':'<circle cx="12" cy="8.2" r="3.4"/><path d="M5.2 20c.9-3.5 3.6-5.3 6.8-5.3s5.9 1.8 6.8 5.3"/>',
 'graph':'<circle cx="12" cy="12" r="2.8"/><circle cx="4.6" cy="6.2" r="1.9"/><circle cx="19.4" cy="6.2" r="1.9"/><circle cx="4.6" cy="17.8" r="1.9"/><circle cx="19.4" cy="17.8" r="1.9"/><path d="M6.3 7.3 9.5 10.2M17.7 7.3 14.5 10.2M6.3 16.7 9.5 13.8M17.7 16.7 14.5 13.8"/>',
 'cal':'<rect x="3.6" y="5" width="16.8" height="15" rx="2.4"/><path d="M3.6 9.8h16.8M8 3.4v3.2M16 3.4v3.2"/>',
 'book':'<path d="M4.4 5.6A2.4 2.4 0 0 1 6.8 3.2H19.2v14.6H6.8a2.4 2.4 0 0 0-2.4 2.4z"/><path d="M8.2 7.8h6.4M8.2 11.6h5"/>',
 'shield':'<path d="M12 3.4 19 5.9v6.3c0 4-3 6.6-7 8-4-1.4-7-4-7-8V5.9z"/><path d="M9.4 11.9 11.5 14l4-4.3"/>',
 'mic':'<rect x="9.2" y="3.2" width="5.6" height="10.6" rx="2.8"/><path d="M5.9 11.4a6.1 6.1 0 0 0 12.2 0M12 17.6v3.2"/>',
 'wallet':'<rect x="3.4" y="6" width="17.2" height="13" rx="2.4"/><path d="M3.4 10.2h12.2a1.9 1.9 0 0 1 0 3.8H3.4"/>',
 'sound':'<path d="M4 9.4h3.4L12 5.6v12.8L7.4 14.6H4z"/><path d="M15.4 9.2a4 4 0 0 1 0 5.6M17.8 6.8a7.4 7.4 0 0 1 0 10.4"/>',
 'lock':'<rect x="5.2" y="10.4" width="13.6" height="9.4" rx="2"/><path d="M8.4 10.4V7.8a3.6 3.6 0 0 1 7.2 0v2.6"/>',
}

def status():
    return ('<div class="status"><span>9:41</span><span class="ic">'
            '<svg width="17" height="11" viewBox="0 0 17 11"><path d="M1 8.4v1.6M4.6 6.2v3.8M8.2 3.6v6.4M11.8 1.4v8.6"/></svg>'
            '<svg width="15" height="11" viewBox="0 0 15 11"><path d="M1 4.2a9 9 0 0 1 13 0M3.8 7a5.3 5.3 0 0 1 7.4 0M7.5 9.8h.01"/></svg>'
            '<svg width="22" height="11" viewBox="0 0 22 11"><rect x=".6" y=".6" width="18" height="9.8" rx="2.6"/><path d="M20.4 4v3"/><rect x="2.4" y="2.4" width="12" height="6.2" rx="1.2" fill="rgba(244,239,231,.8)" stroke="none"/></svg>'
            '</span></div>')

def tabs(active=0):
    items=[('home','今天'),('grid','功能'),('clock','时间'),('chip','设备'),('user','我')]
    out='<div class="tabs">'
    for i,(ic,label) in enumerate(items):
        out+=f'<div class="{"on" if i==active else ""}"><b><svg viewBox="0 0 24 24">{ICON[ic]}</svg></b>{label}</div>'
    return out+'</div>'

def row(t,k,sub,v,on=False):
    s=f'<s>{sub}</s>' if sub else ''
    return f'<div class="row"><span class="t">{t}</span><div class="k">{k}{s}</div><span class="v{" on" if on else ""}">{v}</span></div>'

def tile(ic,k,sub,v):
    return f'<div class="tile"><svg viewBox="0 0 24 24">{ICON[ic]}</svg><div class="k">{k}<s>{sub}</s></div><span class="v">{v}</span></div>'

def graph_svg():
    import math
    cx,cy=170,152; R=[0,60,116]
    nodes=[('我',0,0,15,'me'),('明',1,208,13,'fam'),('芬',1,322,13,'fam'),('晓琳',2,32,10,'fri'),
           ('王叔',2,120,10,'fri'),('护士',2,246,10,'med')]
    s='<svg viewBox="0 0 340 300" style="width:100%;height:auto;display:block;margin-top:8px">'
    for n,ring,ang,r,t in nodes:
        rad=math.radians(ang-90); x=cx+R[ring]*math.cos(rad); y=cy+R[ring]*math.sin(rad)
        if ring: s+=f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="rgba(255,255,255,.16)" stroke-width="1"/>'
    for n,ring,ang,r,t in nodes:
        rad=math.radians(ang-90); x=cx+R[ring]*math.cos(rad); y=cy+R[ring]*math.sin(rad)
        if t=='me': fill='#A8442A'; stroke='none'
        elif t=='med': fill='none'; stroke='rgba(255,255,255,.35)'
        else: fill='rgba(255,255,255,.10)'; stroke='rgba(255,255,255,.22)'
        dash=' stroke-dasharray="2 3"' if t=='med' else ''
        s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1"{dash}/>'
        s+=f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" font-size="9.5" fill="rgba(244,239,231,.9)">{n}</text>'
        s+=f'<text x="{x:.0f}" y="{y+r+13:.0f}" text-anchor="middle" font-size="8" fill="rgba(244,239,231,.34)">{ ["","家人","朋友","医护"][ring] if ring else "本人" }</text>'
    return s+'</svg>'

S=[]

# 01 今天
S.append(f'''<div class="screen" id="s1">{status()}
<div class="wrap"><div class="kick">12 月 3 日 周三 · 08:15</div>
<h1>今天走了<br><span class="num">3,421</span> 步</h1>
<div class="lede">夜里睡了 7 小时 32 分，比上周多 18 分钟。</div>
<div class="hr"></div><div class="rows">
{row("07:20","血压 128 / 82","收缩偏高一点，已在正常范围","稳定",True)}
{row("09:12","客厅 · 没人，灯已关","摄像头刚才看了一眼","")}
{row("12:30","服药 · 两粒","降压药，到点会叫你","待提醒")}
{row("10.28","想再去一次颐和园","这句话是从聊天里记下的","记忆")}
</div></div>
<div class="foot">今天没有需要你决定的事。</div>{tabs(0)}</div>''')

# 02 功能
S.append(f'''<div class="screen" id="s2">{status()}
<div class="wrap"><div class="kick">全部功能 · 六块</div>
<h1>六件事<br>各管一摊</h1>
<div class="rows" style="margin-top:26px">
{tile('graph','关系图谱','11 人 · 三层，谁最近来过都在','11')}
{tile('cal','日程','今天 3 件，下一件 12:30','3')}
{tile('book','人生自传','41 篇 · 第 5 章在写','62%')}
{tile('shield','智能守护','近 7 天没有异常','0')}
{tile('mic','会议纪要','昨天 2 通电话已转写','2')}
{tile('wallet','财务','这个月还剩 2,840 元','¥')}
</div></div>{tabs(1)}</div>''')

# 03 关系图谱
S.append(f'''<div class="screen" id="s3">{status()}
<div class="wrap"><div class="kick">关系图谱 · 11 人 3 层</div>
<h1>这些人<br>围着你</h1>
{graph_svg()}
<div class="rows" style="margin-top:6px">
{row("","女儿 李明","每周 3 次通话 · 最近 2 天前","家人")}
{row("","老伴 王淑芬","同住 · 共同记忆 128 条","家人")}
</div></div></div>''')

# 04 日程
S.append(f'''<div class="screen" id="s4">{status()}
<div class="wrap"><div class="kick">12 月 3 日 周三</div>
<h1>今天只有<br>三件事</h1>
<div class="tl">
<div class="e"><div class="t">08:15</div><div class="x">起床 · 已经记录</div><div class="s">睡得好，7 小时 32 分</div></div>
<div class="e acc"><div class="t">12:30</div><div class="x">服药 · 两粒</div><div class="s">降压药，还有 2 小时 15 分</div></div>
<div class="e"><div class="t">15:00</div><div class="x">社区医生上门</div><div class="s">复诊 · 量血压</div></div>
<div class="e"><div class="t">19:00</div><div class="x">和女儿视频</div><div class="s">例行的周三通话</div></div>
</div></div>
<div class="foot">上午的散步已经走完了，1,860 步。</div>{tabs(2)}</div>''')

# 05 人生自传
S.append(f'''<div class="screen" id="s5">{status()}
<div class="wrap"><div class="kick">人生自传 · 第 5 章在写</div>
<h1>六十年<br>写下 <span class="num">41</span> 篇</h1>
<div class="lede">它昨晚整理了 3 段 1978 年的录音，等你确认。</div>
<div class="rows" style="margin-top:20px">
<div class="chap"><span class="i">01</span><div class="k">童年 · 保定<s><i style="width:100%"></i></s></div><span class="v">12</span></div>
<div class="chap"><span class="i">02</span><div class="k">求学 · 清华<s><i style="width:100%"></i></s></div><span class="v">9</span></div>
<div class="chap"><span class="i">03</span><div class="k">教书 · 三十年<s><i style="width:80%"></i></s></div><span class="v">14</span></div>
<div class="chap"><span class="i">04</span><div class="k">退休 · 现在<s><i style="width:25%"></i></s></div><span class="v">6</span></div>
<div class="chap"><span class="i">05</span><div class="k">还在讲的 · 未命名<s><i style="width:8%"></i></s></div><span class="v">—</span></div>
</div></div>{tabs(1)}</div>''')

# 06 智能守护
S.append(f'''<div class="screen" id="s6">{status()}
<div class="wrap"><div class="kick">智能守护 · 近 7 天</div>
<h1>这七天<br>没有异常</h1>
<div class="hero" style="text-align:left"><span class="n num">0</span><span class="u">次需要处理</span></div>
<div class="rows" style="margin-top:22px">
{row("11:04","拦下一通推销电话","同一个号码被 14 个人标记过","已拦")}
{row("昨天","深夜未归提醒 · 23:40","女儿已经确认你在家","已确认")}
{row("昨天","用药未确认 · 12:35","补了一次提醒，吃了","已补")}
</div></div>{tabs(3)}</div>''')

# 07 会议纪要
S.append(f'''<div class="screen" id="s7">{status()}
<div class="wrap"><div class="kick">会议纪要 · 今天 14:20</div>
<h1>刚才那通电话<br>记在这里了</h1>
<div class="lede" style="color:rgba(244,239,231,.8);font-size:13.5px">女儿周末回来吃饭；下周三体检要空腹；外孙的钢琴比赛在 12 月 14 日。</div>
<div class="rows" style="margin-top:24px">
<div class="row" style="display:block;padding:14px 0"><div class="quote">“爸，周末我回去做饭。”<s>14:22 · 女儿</s></div></div>
<div class="row" style="display:block;padding:14px 0"><div class="quote">“体检是周三早上，别吃早饭。”<s>14:26 · 女儿</s></div></div>
<div class="row" style="display:block;padding:14px 0"><div class="quote">“知道，我记着。”<s>14:26 · 本人</s></div></div>
</div></div>
<div class="foot">12 分钟 · 已转写，原声保留 30 天。</div>{tabs(2)}</div>''')

# 08 财务
S.append(f'''<div class="screen" id="s8">{status()}
<div class="wrap"><div class="kick">财务管家 · 12 月</div>
<h1>这个月<br>还剩 <span class="num">2,840</span></h1>
<div class="bars">
<div class="lab" style="height:72%"><div style="height:100%"></div></div>
<div class="lab" style="height:38%"><div style="height:100%"></div></div>
<div class="lab" style="height:86%"><div style="height:100%"></div></div>
<div class="lab on" style="height:100%"><div style="height:100%"></div></div>
</div>
<div class="rows" style="margin-top:6px">
{row("","餐饮","本月 18 笔","1,240")}
{row("","医疗","挂号与药","680")}
{row("","其他","水电、日用","1,440")}
</div></div>
<div class="foot">收入 6,200 · 支出 3,360 · 没有异常支出。</div>{tabs(1)}</div>''')

# 09 时间线
S.append(f'''<div class="screen" id="s9">{status()}
<div class="wrap"><div class="kick">20:10 · 回看今天</div>
<h1>一天<br>一条线</h1>
<div class="tl">
<div class="e"><div class="t">08:15</div><div class="x">起床 · 卧室</div><div class="s">心率 68 · 睡了 7.5 小时</div></div>
<div class="e"><div class="t">10:30</div><div class="x">下楼散步 · 小区</div><div class="s">1,860 步 · 遇到王叔</div></div>
<div class="e"><div class="t">13:45</div><div class="x">午睡 · 客厅</div><div class="s">光线充足 · 没有人说话</div></div>
<div class="e acc"><div class="t">19:00</div><div class="x">和女儿视频</div><div class="s">12 分钟 · 已转成纪要</div></div>
<div class="e"><div class="t">20:05</div><div class="x">关灯 · 卧室</div><div class="s">它把客厅的设备都检查了一遍</div></div>
</div></div>
<div class="foot">每条都能点开当时的原始片段。</div>{tabs(2)}</div>''')

# 10 设备
S.append(f'''<div class="screen" id="s10">{status()}
<div class="wrap"><div class="kick">设备 · 20 台在线</div>
<h1>二十台<br>都在</h1>
<div class="hero" style="margin-top:18px"><span class="n num" style="font-size:86px">20</span><span class="u">台 · 0 台离线</span></div>
<div class="grp">随身</div>
{tile('chip','Evans 佩戴端','电量 68% · 已连接','2')}
{tile('clock','手表','电量 42% · 已连接','2')}
<div class="grp">家居</div>
{tile('home','客厅灯 · 温湿度','自动 · 22.4℃','4')}
{tile('lock','门磁 · 卧室','已关好','4')}
<div class="grp">医疗</div>
{tile('shield','血压计','今晨 08:40 同步','1')}
</div>{tabs(3)}</div>''')

# 11 我的
S.append(f'''<div class="screen" id="s11">{status()}
<div class="wrap"><div class="kick">账户</div>
<h1>李建国</h1>
<div class="lede" style="margin-top:8px">68 岁 · 退休教师 · 与老伴同住</div>
<div class="grp" style="margin-top:26px">家属能看见的（3 / 5）</div>
<div class="auth">
<div class="on"><b></b>风险</div><div class="on"><b></b>设备</div><div class="on"><b></b>纪要</div>
<div><b></b>录音</div><div><b></b>位置</div>
</div>
<div class="rows" style="margin-top:26px">
{row("","家属与授权","女儿、儿子 · 按块给，可单独收回","2 人")}
{row("","隐私与数据","全部留在家里的盒子，不上传","本地")}
{row("","语音与方言","普通话 · 慢速","默认")}
{row("","关于 Evans","版本 1.2.0","")}
</div></div>{tabs(4)}</div>''')

html=f'''<!doctype html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=390, initial-scale=1"><style>{CSS}</style></head>
<body>{''.join(S)}</body></html>'''
out=pathlib.Path('/root/evans-folio/src/evans-companion/static/mobile/gallery7.html')
out.write_text(html,encoding='utf-8')
print('written',out,len(html))