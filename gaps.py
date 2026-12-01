import asyncio, json
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1200, "height": 850})
        await pg.goto("file:///root/evans-folio/index.html", wait_until="load")
        await pg.wait_for_timeout(2500)
        data = await pg.evaluate("""() => {
          const MM = 96/25.4;
          const out = [];
          document.querySelectorAll('.page').forEach((sec, i) => {
            const pad = sec.querySelector('.pad');
            if (!pad) return;
            const pr = pad.getBoundingClientRect();
            const kids = [...pad.children].map(k => {
              const r = k.getBoundingClientRect();
              return {cls: k.className.slice(0,18), top: +((r.top-pr.top)/MM).toFixed(1),
                      h: +(r.height/MM).toFixed(1), bottom: +((r.bottom-pr.top)/MM).toFixed(1)};
            });
            const gaps = [];
            for (let j=1;j<kids.length;j++) gaps.push(+(kids[j].top - kids[j-1].bottom).toFixed(1));
            out.push({page: i+1, padH: +(pr.height/MM).toFixed(1), kids, gaps});
          });
          return out;
        }""")
        for d in data:
            print("P%d padH=%.1f" % (d["page"], d["padH"]), "gaps=", d["gaps"])
            for k in d["kids"]:
                print("    top%6.1f h%6.1f  %s" % (k["top"], k["h"], k["cls"]))
        await b.close()

asyncio.run(main())