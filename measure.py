import glob, json, sys
from playwright.sync_api import sync_playwright

cands = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")
exe = cands[0] if cands else None
OUT = "/root/evans-folio/pv2"
import os; os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=2)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("file:///root/evans-folio/index.html", wait_until="load")
    pg.wait_for_timeout(1500)
    data = pg.evaluate("""() => {
      const MM = 96/25.4;
      const out = [];
      document.querySelectorAll('.page').forEach((pg, i) => {
        const r = pg.getBoundingClientRect();
        let maxB = 0, who = '';
        const scope = pg.querySelector('.pad') || pg;
        Array.from(scope.children).forEach(el => {
          if (el.closest('.foot')) return;
          const b = el.getBoundingClientRect();
          if (b.height < 1 || b.width < 1) return;
          const bot = b.bottom - r.top;
          if (bot > maxB) { maxB = bot; who = el.className || el.tagName; }
        });
        // content box bottom = pad bottom (11mm) => usable bottom
        const usableBottom = r.height - 11*MM;
        out.push({page: i+1, pageH_mm: +(r.height/MM).toFixed(1),
                  contentBottom_mm: +(maxB/MM).toFixed(1),
                  gapToPadBottom_mm: +((usableBottom-maxB)/MM).toFixed(1),
                  gapToPageBottom_mm: +((r.height-maxB)/MM).toFixed(1), last: String(who).slice(0,40)});
      });
      return out;
    }""")
    imgs = pg.evaluate("()=>[...document.images].map(i=>({s:i.getAttribute('src'),w:i.naturalWidth})).filter(i=>!i.w)")
    for d in data:
        print(f"p{d['page']} bottom={d['contentBottom_mm']}mm gapPad={d['gapToPadBottom_mm']}mm last={d['last']}")
    print("BROKEN:", imgs)
    print("ERRORS:", errs)
    for i, el in enumerate(pg.query_selector_all(".page")):
        el.screenshot(path=f"{OUT}/p{i+1}.png")
    b.close()