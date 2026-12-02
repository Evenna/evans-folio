import glob, json
from playwright.sync_api import sync_playwright

exe = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")[0]
SEL = [".head", ".p5intro", ".p5cap", ".p5mod", ".p5quote", ".p5stat", ".p5detail", ".p5axo", ".tb5", ".p5ph", ".foot"]
MM = 96 / 25.4

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1400, "height": 1000}, device_scale_factor=1)
    pg.goto("file:///root/evans-folio/index.html", wait_until="load")
    pg.wait_for_timeout(2500)
    data = pg.evaluate("""(sels) => {
      const sec = document.querySelectorAll('section.page')[4];
      const sb = sec.getBoundingClientRect();
      const out = {};
      sels.forEach(s => {
        out[s] = [...sec.querySelectorAll(s)].map(e => {
          const r = e.getBoundingClientRect();
          return {x:+( (r.left-sb.left)/MM ).toFixed(1), y:+((r.top-sb.top)/MM).toFixed(1),
                  w:+(r.width/MM).toFixed(1), h:+(r.height/MM).toFixed(1)};
        });
      });
      return out;
    }""".replace("MM", str(MM)), SEL)
    b.close()

items = []
for s, boxes in data.items():
    for i, bx in enumerate(boxes):
        items.append((f"{s}[{i}]", bx))

def ov(a, b):
    x = max(0, min(a['x']+a['w'], b['x']+b['w']) - max(a['x'], b['x']))
    y = max(0, min(a['y']+a['h'], b['y']+b['h']) - max(a['y'], b['y']))
    return x, y

print("== boxes (mm, relative to page) ==")
for n, bx in items:
    print(f"{n:16s} x{bx['x']:7.1f} y{bx['y']:7.1f} w{bx['w']:6.1f} h{bx['h']:6.1f}  right={bx['x']+bx['w']:6.1f} bottom={bx['y']+bx['h']:6.1f}")

print("\n== overlaps > 0.5mm both axes ==")
for i in range(len(items)):
    for j in range(i+1, len(items)):
        n1, a = items[i]; n2, b2 = items[j]
        if n1.split('[')[0] == n2.split('[')[0]:
            continue
        x, y = ov(a, b2)
        if x > 0.5 and y > 0.5:
            print(f"  {n1} × {n2}: {x:.1f} × {y:.1f} mm")