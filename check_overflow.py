import asyncio, json, sys
from playwright.async_api import async_playwright

PAGE_URL = "file:///root/evans-folio/index.html"

JS = r"""
() => {
  const out = [];
  const pages = [...document.querySelectorAll('section.page')];
  pages.forEach((pg, i) => {
    const pad = pg.querySelector('.pad') || pg;
    const pr = pad.getBoundingClientRect();
    // 1) horizontal overflow vs pad box
    pad.querySelectorAll('*').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.width === 0 && r.height === 0) return;
      if (r.right > pr.right + 1.5 || r.left < pr.left - 1.5) {
        out.push({page:i+1, kind:'overflowX', tag:el.tagName.toLowerCase(), cls:el.className||'',
                  left:+(r.left-pr.left).toFixed(1), right:+(r.right-pr.left).toFixed(1),
                  text:(el.textContent||'').trim().slice(0,40)});
      }
      // 2) clipped content (overflow hidden while content taller/wider)
      const cs = getComputedStyle(el);
      if ((cs.overflow==='hidden'||cs.overflowY==='hidden') && el.scrollHeight > el.clientHeight + 2 && el.clientHeight>0) {
        out.push({page:i+1, kind:'clipY', tag:el.tagName.toLowerCase(), cls:el.className||'',
                  scroll:el.scrollHeight, client:el.clientHeight,
                  text:(el.textContent||'').trim().slice(0,40)});
      }
    });
    // 3) vertical overflow past page bottom padding
    const sec = pg.getBoundingClientRect();
    pad.querySelectorAll('.steps,.cards,.hr,.tail,figure,p,.vec').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.bottom > sec.bottom - 2) out.push({page:i+1, kind:'pastPage', tag:el.tagName.toLowerCase(), cls:el.className||'', over:+(r.bottom-sec.bottom).toFixed(1)});
    });
  });
  return out;
}
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1400, "height": 990})
        await pg.emulate_media(media="print")
        await pg.goto(PAGE_URL, wait_until="networkidle")
        await pg.wait_for_timeout(600)
        issues = await pg.evaluate(JS)
        for it in issues:
            print(json.dumps(it, ensure_ascii=False))
        print("ISSUES:", len(issues))
        await b.close()

asyncio.run(main())