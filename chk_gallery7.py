import glob, json
from playwright.sync_api import sync_playwright
exe = glob.glob('/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome')[0]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
    pg = b.new_page(viewport={'width':390,'height':844})
    pg.goto('file:///root/evans-folio/src/evans-companion/static/mobile/gallery7.html')
    pg.wait_for_timeout(800)
    out = pg.evaluate('''() => {
      const res = [];
      for (const s of document.querySelectorAll('.screen')) {
        const sb = s.getBoundingClientRect();
        const over = [];
        for (const el of s.querySelectorAll('*')) {
          const r = el.getBoundingClientRect();
          if (r.width === 0) continue;
          if (r.right > sb.right + 0.5 || r.bottom > sb.bottom + 0.5 || r.left < sb.left - 0.5) {
            over.push([el.className||el.tagName, Math.round(r.left-sb.left), Math.round(r.top-sb.top), Math.round(r.right-sb.left), Math.round(r.bottom-sb.top)]);
          }
        }
        const wrap = s.querySelector('.wrap');
        const tab = s.querySelector('.tabs');
        const tr = tab ? tab.getBoundingClientRect() : null;
        let cb = 0;
        if (wrap) for (const el of wrap.querySelectorAll('*')) {
          const r = el.getBoundingClientRect();
          if (r.width) cb = Math.max(cb, r.bottom - sb.top);
        }
        res.push({id:s.id, contentBottom:Math.round(cb), tabTop: tr?Math.round(tr.top-sb.top):null, over:over.slice(0,5), n:over.length});
      }
      return res;
    }''')
    print(json.dumps(out, ensure_ascii=False, indent=1))
    b.close()