#!/usr/bin/env python3
"""build_intro.py — docs/PROJECT-APP-INTRO.md -> project.html (single-file dark reader)"""
import re, markdown, pathlib

SRC = pathlib.Path('docs/PROJECT-APP-INTRO.md')
OUT = pathlib.Path('project.html')

md_text = SRC.read_text(encoding='utf-8')

# strip the leading H1 blockquote meta into a header handled by template
body_html = markdown.markdown(
    md_text,
    extensions=['tables', 'sane_lists', 'attr_list'],
    output_format='html5',
)

# build TOC from h2
toc = []
used = {}
def slug(t):
    s = re.sub(r'[^\w\u4e00-\u9fff]+', '-', t).strip('-').lower()
    base = s or 'sec'
    n = used.get(base, 0) + 1
    used[base] = n
    return base if n == 1 else f'{base}-{n}'

def h2_sub(m):
    title = re.sub(r'<[^>]+>', '', m.group(1))
    sid = slug(title)
    toc.append((sid, title))
    return f'<h2 id="{sid}">{m.group(1)}</h2>'

body_html = re.sub(r'<h2>(.*?)</h2>', h2_sub, body_html, flags=re.S)

# horizontal rule before top-level parts -> part divider
body_html = body_html.replace('<hr />', '<div class="rule"></div>')

toc_html = '\n'.join(
    f'<a href="#{sid}"><span>{i:02d}</span>{t}</a>'
    for i, (sid, t) in enumerate(toc, 1)
)

HTML = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Evans · 项目与 App 完整说明</title>
<meta name="description" content="Evans 毕业设计项目整体说明与手机端 App 全部 18 屏介绍">
<style>
  :root{{
    --bg:#0B0A09; --bg2:#100E0C; --fg:#D9D4CC; --dim:#8E8780; --dim2:#6B655F;
    --line:rgba(255,255,255,.09); --accent:#C0703F; --warm:rgba(200,150,110,.10);
    --sans:"Inter","SF Pro Text",-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  }}
  *{{box-sizing:border-box}}
  html{{-webkit-text-size-adjust:100%}}
  body{{
    margin:0; background:var(--bg); color:var(--fg);
    font-family:var(--sans); font-size:16.5px; line-height:1.85;
    letter-spacing:-.005em; -webkit-font-smoothing:antialiased;
  }}
  /* 一整片极柔和暖光，底部渐黑 —— 与 App 界面同一套光 */
  body::before{{
    content:""; position:fixed; inset:0; z-index:-1; pointer-events:none;
    background:
      radial-gradient(120% 70% at 50% -10%, rgba(196,146,104,.16), transparent 60%),
      radial-gradient(80% 50% at 80% 20%, rgba(160,110,90,.07), transparent 70%),
      linear-gradient(#0C0B0A 0%, #0B0A09 60%, #08080A 100%);
  }}
  .wrap{{max-width:1096px; margin:0 auto; padding:0 24px; display:flex; gap:52px}}
  /* ---- 侧栏目录 ---- */
  aside{{
    width:236px; flex:0 0 236px; position:sticky; top:0; height:100vh;
    padding:44px 0 40px; font-size:13px; line-height:1.5;
  }}
  aside .brand{{color:var(--dim2); letter-spacing:.18em; font-size:10.5px; text-transform:uppercase; margin-bottom:22px}}
  aside .brand b{{display:block;color:var(--fg);letter-spacing:.02em;font-size:15px;text-transform:none;margin-top:6px;font-weight:500}}
  aside nav{{display:flex; flex-direction:column; gap:6px; overflow:auto; max-height:calc(100vh - 200px); scrollbar-width:none}}
  aside nav::-webkit-scrollbar{{display:none}}
  aside a{{
    color:var(--dim); text-decoration:none; padding:5px 0 5px 0; display:flex; gap:10px;
    border-left:1px solid transparent; padding-left:12px; margin-left:-12px; transition:color .18s;
  }}
  aside a span{{color:var(--dim2); font-variant-numeric:tabular-nums; font-size:11px; padding-top:3px; flex:0 0 20px; letter-spacing:.02em}}
  aside a:hover{{color:var(--fg)}}
  aside a.on{{color:var(--fg); border-left-color:var(--accent)}}
  aside .foot{{margin-top:26px; color:var(--dim2); font-size:11.5px; line-height:1.7}}

  main{{flex:1; min-width:0; max-width:720px; padding:72px 0 140px}}
  .mast{{margin-bottom:64px}}
  .mast .kicker{{color:var(--dim2); font-size:10.5px; letter-spacing:.22em; text-transform:uppercase}}
  .mast h1{{font-size:38px; line-height:1.28; font-weight:500; letter-spacing:-.02em; margin:18px 0 16px}}
  .mast .meta{{color:var(--dim); font-size:13.5px; line-height:1.9}}
  .mast .meta em{{font-style:normal; color:var(--fg)}}

  h1{{
    font-size:26px; font-weight:500; letter-spacing:.01em; line-height:1.4;
    margin:96px 0 4px; color:#F2EDE6;
  }}
  h1::after{{content:""; display:block; width:44px; height:1px; background:var(--accent); opacity:.7; margin:18px 0 30px}}
  h2{{
    font-size:22px; font-weight:500; letter-spacing:-.015em; line-height:1.5;
    margin:72px 0 20px; padding-top:26px; border-top:1px solid var(--line);
  }}
  h3{{font-size:16.5px; font-weight:600; letter-spacing:-.01em; margin:38px 0 12px; color:#EDE8E1}}
  h4{{font-size:15px;font-weight:600;margin:26px 0 8px;color:#E6E0D8}}
  p{{margin:0 0 18px; color:#CFC9C1; max-width:40em}}
  strong{{color:#F0EBE4; font-weight:600}}
  em{{font-style:normal; color:var(--dim)}}
  a{{color:var(--accent); text-decoration:none; border-bottom:1px solid rgba(192,112,63,.35)}}
  ul,ol{{margin:0 0 18px; padding-left:1.25em}}
  li{{margin:0 0 7px; color:#CFC9C1}}
  li::marker{{color:var(--dim2)}}
  code{{font-family:"SF Mono",ui-monospace,Menlo,monospace; font-size:.86em; background:rgba(255,255,255,.05); padding:1px 5px; border-radius:4px; color:#E3D8CB}}
  blockquote{{
    margin:22px 0; padding:16px 20px; border-left:2px solid rgba(192,112,63,.55);
    background:var(--warm); border-radius:0 8px 8px 0; color:#E2DAD0;
  }}
  blockquote p{{margin:0; color:#E2DAD0}}
  .rule{{height:1px; background:linear-gradient(90deg,rgba(192,112,63,.5),rgba(192,112,63,.05)); margin:64px 0}}
  table{{width:100%; border-collapse:collapse; margin:20px 0 26px; font-size:14px; line-height:1.7}}
  th,td{{text-align:left; padding:11px 14px 11px 0; border-bottom:1px solid var(--line); vertical-align:top}}
  th{{color:var(--dim); font-weight:500; font-size:11.5px; letter-spacing:.08em; text-transform:uppercase; white-space:nowrap}}
  td{{color:#CFC9C1}}
  tbody tr:hover td{{background:rgba(255,255,255,.018)}}
  td:first-child{{color:#EBE5DE}}
  .tbl{{overflow-x:auto}}
  .tbl table{{min-width:470px}}

  @media (max-width:1000px){{
    .wrap{{display:block; padding:0 22px}}
    aside{{
      position:static; width:auto; height:auto; flex:none; padding:26px 0 8px;
      border-bottom:1px solid var(--line); margin-bottom:8px;
    }}
    aside .brand{{margin-bottom:14px}}
    aside nav{{flex-direction:row; flex-wrap:wrap; gap:6px; max-height:none}}
    aside a{{border:1px solid var(--line); border-radius:99px; padding:4px 11px; margin:0; font-size:12px}}
    aside a span{{display:none}}
    aside a.on{{border-color:rgba(192,112,63,.6); color:var(--fg)}}
    aside .foot{{display:none}}
    main{{padding:34px 0 90px}}
    .mast{{margin-bottom:40px}}
    .mast h1{{font-size:28px}}
    body{{font-size:16px; line-height:1.9}}
    h2{{font-size:19.5px; margin:52px 0 16px; padding-top:22px}}
    h3{{font-size:16px; margin:30px 0 10px}}
    table{{font-size:13.5px}}
    th,td{{padding:9px 12px 9px 0}}
  }}
  @media (prefers-reduced-motion:no-preference){{
    .mast,h2,h3,p,table,blockquote{{opacity:0; transform:translateY(6px); animation:in .5s ease forwards}}
    @keyframes in{{to{{opacity:1;transform:none}}}}
  }}
</style>
</head>
<body>
<div class="wrap">
  <aside>
    <div class="brand">EVANS<b>项目与 App 说明</b></div>
    <nav id="toc">{toc_html}</nav>
    <div class="foot">张一文 · 清华美院 艺术与科技<br>2026 · 指导教师 付志勇</div>
  </aside>
  <main>
    <div class="mast">
      <div class="kicker">Graduation Project · 2026</div>
      <h1>Evans · 项目与 App 完整说明</h1>
      <div class="meta">
        <em>张一文</em> · 清华大学美术学院 艺术与科技 · 指导教师 <em>付志勇</em><br>
        全文两部分：毕设项目整体 ／ 手机端 App 全部 18 屏
      </div>
    </div>
    <article id="doc">{body_html}</article>
  </main>
</div>
<script>
  // 去掉重复的首个 H1 与 meta 引用块（改由页头呈现）
  (function(){{
    var doc=document.getElementById('doc');
    var h1=doc.querySelector('h1'); if(h1) h1.remove();
    var bq=doc.querySelector('blockquote'); if(bq) bq.remove();
    // 表格包一层横向滚动
    doc.querySelectorAll('table').forEach(function(t){{
      if(t.parentElement.classList.contains('tbl')) return;
      var w=document.createElement('div'); w.className='tbl';
      t.parentNode.insertBefore(w,t); w.appendChild(t);
    }});
    // 滚动高亮
    var links=[].slice.call(document.querySelectorAll('#toc a'));
    var heads=links.map(function(a){{return document.getElementById(a.getAttribute('href').slice(1));}});
    var obs=new IntersectionObserver(function(es){{
      es.forEach(function(e){{
        if(!e.isIntersecting) return;
        var i=heads.indexOf(e.target);
        if(i<0) return;
        links.forEach(function(l){{l.classList.remove('on')}});
        links[i].classList.add('on');
      }});
    }},{{rootMargin:'-15% 0px -75% 0px'}});
    heads.forEach(function(h){{if(h) obs.observe(h);}});
  }})();
</script>
</body>
</html>"""

OUT.write_text(HTML, encoding='utf-8')
print(f'{OUT} {len(HTML)} bytes, {len(toc)} sections')