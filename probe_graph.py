import asyncio, glob
from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:8767/mobile/index.html"

async def main():
    exe = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")[0]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=exe, args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        await pg.goto(BASE)
        await pg.click(".tab[data-target='modules']")
        await pg.wait_for_timeout(1200)
        data = await pg.evaluate("""() => {
          const r = s => { const e=document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return {t:Math.round(b.top),b:Math.round(b.bottom),h:Math.round(b.height),w:Math.round(b.width)}; };
          const svg=document.querySelector('#graphSvg'); const vb=svg.getAttribute('viewBox');
          const texts=[...svg.querySelectorAll('text')].map(t=>t.getBoundingClientRect());
          const maxb = texts.length? Math.round(Math.max(...texts.map(t=>t.bottom))) : 0;
          const maxTop = texts.length? Math.round(Math.min(...texts.map(t=>t.top))) : 0;
          return {card:r('.graph-card'), stage:r('.graph-stage'), svg:r('#graphSvg'), vb, maxLabelBottom:maxb, minLabelTop:maxTop,
                  scrollH: document.querySelector('.scroll-area').scrollHeight};
        }""")
        print(data)
        await b.close()

asyncio.run(main())