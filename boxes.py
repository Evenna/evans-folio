import asyncio, sys, json
from playwright.async_api import async_playwright

PAGE = int(sys.argv[1]) if len(sys.argv) > 1 else 2
SEL = sys.argv[2] if len(sys.argv) > 2 else ".head,.chip,.collage,.collage figure,svg,.iso-wrap,.iso-plane .pl,.iso-plane .axis,.tail,.hr,.ev"

JS = """
([pageNo, sel]) => {
  const pg = document.querySelectorAll('section.page')[pageNo-1];
  const pr = pg.getBoundingClientRect();
  const mm = 96/25.4; // css px per mm at 96dpi -> but page is 297mm wide
  const k = pr.width / 297;
  const out = [];
  sel.split(',').forEach(s => {
    pg.querySelectorAll(s.trim()).forEach(el => {
      const r = el.getBoundingClientRect();
      out.push({sel:s.trim(), tag:el.tagName.toLowerCase(), cls:(el.className.baseVal!==undefined?el.className.baseVal:el.className)||'',
        x:+((r.left-pr.left)/k).toFixed(1), y:+((r.top-pr.top)/k).toFixed(1),
        w:+(r.width/k).toFixed(1), h:+(r.height/k).toFixed(1),
        txt:(el.textContent||'').trim().slice(0,18)});
    });
  });
  return {page:[+ (pr.width/k).toFixed(1), +(pr.height/k).toFixed(1)], out};
}
"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1400, "height": 990})
        await pg.emulate_media(media="print")
        await pg.goto("file:///root/evans-folio/index.html", wait_until="networkidle")
        await pg.wait_for_timeout(500)
        res = await pg.evaluate(JS, [PAGE, SEL])
        print("page", res["page"])
        for it in res["out"]:
            print(f'{it["sel"]:<18}{it["tag"]:<8}{it["cls"][:22]:<24}x={it["x"]:>7} y={it["y"]:>7} w={it["w"]:>7} h={it["h"]:>6}  {it["txt"]}')
        await b.close()

asyncio.run(main())