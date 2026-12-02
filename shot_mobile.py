import asyncio, shutil, os, pathlib, re, http.server, socketserver, threading, functools

SRC = pathlib.Path('/root/evans-folio/src/evans-companion/static/mobile')
OUT = pathlib.Path('/root/evans-folio/mobile_shots'); OUT.mkdir(exist_ok=True)
TMP = pathlib.Path('/tmp/mob'); 
if TMP.exists(): shutil.rmtree(TMP)
TMP.mkdir()
for f in ['index.html','mobile.css','mobile.js']:
    shutil.copy(SRC/f, TMP/f)
h = (TMP/'index.html').read_text()
h = h.replace('/mobile-assets/mobile.css','mobile.css').replace('/mobile-assets/mobile.js','mobile.js')
(TMP/'index.html').write_text(h)

os.chdir(TMP)
Handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(TMP))
class Q(socketserver.TCPServer): allow_reuse_address=True
srv = Q(('127.0.0.1', 8765), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()

from playwright.async_api import async_playwright

DEMO = """
document.getElementById('sceneText').textContent='客厅 · 光线充足 · 状态平稳';
document.getElementById('adviceText').textContent='已独坐 90 分钟，建议起身倒杯水';
document.getElementById('sceneTime') || null;
document.getElementById('analyzeCount').textContent='18';
document.getElementById('lastAnalyzeAt').textContent='2 分钟前';
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--force-color-profile=srgb','--font-render-hinting=none'])
        ctx = await b.new_context(viewport={'width':390,'height':844}, device_scale_factor=3,
                                  is_mobile=True, has_touch=True,
                                  user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
        pg = await ctx.new_page()
        await pg.goto('http://127.0.0.1:8765/index.html', wait_until='networkidle')
        await pg.wait_for_timeout(1500)
        await pg.evaluate(DEMO)
        await pg.wait_for_timeout(400)
        m = await pg.evaluate('''()=>{const sa=document.querySelector('.scroll-area'),tb=document.querySelector('.tabbar');
            return {sh:sa.scrollHeight, ch:sa.clientHeight, tb:Math.round(tb.getBoundingClientRect().height)};}''')
        print('HOME', m)
        await pg.screenshot(path=str(OUT/'home.png'))

        for tab in ['modules','timeline','devices','profile']:
            await pg.click(f'.tab[data-target="{tab}"]')
            await pg.wait_for_timeout(900)
            if tab == 'modules':
                await pg.evaluate(DEMO)
            await pg.screenshot(path=str(OUT/f'{tab}.png'))
            # second view: scroll down
            await pg.evaluate("document.querySelector('.scroll-area').scrollTop = 0")
        # scrolled views
        for tab, sc in [('modules', 900), ('modules', 1500), ('timeline', 0)]:
            await pg.click(f'.tab[data-target="{tab}"]')
            await pg.wait_for_timeout(600)
            await pg.evaluate(f"document.querySelector('.scroll-area').scrollTop = {sc}")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=str(OUT/f'{tab}_{sc}.png'))

        # element shots (real UI cards)
        await pg.click('.tab[data-target="modules"]'); await pg.wait_for_timeout(700)
        await pg.evaluate("document.querySelector('.scroll-area').scrollTop = 0")
        els = {'.graph-card':'card_graph', '.story-card':'card_story', '.guard-card':'card_guard'}
        for sel, name in els.items():
            el = await pg.query_selector(sel)
            if el:
                try:
                    await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
                    await el.screenshot(path=str(OUT/f'{name}.png'))
                except Exception as e:
                    print('ERR', name, e)
        g = await pg.evaluate('''() => {
          const svg=document.querySelector('#graphSvg');
          const ts=[...svg.querySelectorAll('text')].map(t=>+t.getAttribute('y'));
          const cs=[...svg.querySelectorAll('circle')].map(c=>+c.getAttribute('cy')+ +c.getAttribute('r'));
          const st=document.querySelector('.graph-stage').getBoundingClientRect();
          const cd=document.querySelector('.graph-card').getBoundingClientRect();
          return {vb:svg.getAttribute('viewBox'), maxTextY:Math.max(...ts), maxCircleBottom:Math.max(...cs),
                  stageH:Math.round(st.height), stageBottom:Math.round(st.bottom), cardBottom:Math.round(cd.bottom)};
        }''')
        print('GRAPH', g)
        await pg.click('.tab[data-target="home"]'); await pg.wait_for_timeout(600)
        el = await pg.query_selector('.greeting-card')
        if el: await el.screenshot(path=str(OUT/'card_greet.png'))
        el = await pg.query_selector('.metrics-row')
        if el: await el.screenshot(path=str(OUT/'card_metrics.png'))
        el = await pg.query_selector('.scene-card')
        if el: await el.screenshot(path=str(OUT/'card_scene.png'))
        await b.close()

asyncio.run(main())
srv.shutdown()
print('shots:', sorted(x.name for x in OUT.glob('*.png')))