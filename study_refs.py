import sys
import numpy as np
from PIL import Image

def analyze(path, name):
    im = Image.open(path).convert('RGB')
    W, H = im.size
    a = np.array(im).astype(np.int16)
    g = a.mean(axis=2)

    # 底色 = 众数亮度区间
    hist, edges = np.histogram(g, bins=32, range=(0, 256))
    bgbin = int(np.argmax(hist))
    bg = (edges[bgbin] + edges[bgbin+1]) / 2
    print(f"\n=== {name}  {W}x{H}  aspect={W/H:.2f}  底色亮度≈{bg:.0f} "
          f"({'白纸' if bg>180 else '暗底' if bg<80 else '中灰'})")

    # 墨迹（与底色的偏离）
    ink = np.abs(g - bg) > 28

    # 版心：去掉最外圈 1% 噪声
    rows = ink.mean(axis=1); cols = ink.mean(axis=0)
    def span(v, thr=0.012):
        idx = np.where(v > thr)[0]
        return (int(idx[0]), int(idx[-1])) if len(idx) else (0, len(v)-1)
    t, b = span(rows); l, r = span(cols)
    print(f"版心: 上{t/H*100:.1f}% 下{(H-b)/H*100:.1f}% 左{l/W*100:.1f}% 右{(W-r)/W*100:.1f}%")

    # 列切分：找宽度 >2% 的空白列带
    colink = ink.mean(axis=0)
    gaps = []
    run = None
    for x in range(W):
        if colink[x] < 0.02:
            run = x if run is None else run
        else:
            if run is not None and x-run > W*0.02: gaps.append((run, x))
            run = None
    print(f"竖向空白带 {len(gaps)} 条: " + ", ".join(f"{g0/W*100:.0f}–{g1/W*100:.0f}%" for g0, g1 in gaps[:8]))

    # 行切分
    rowink = ink.mean(axis=1)
    hg = []; run=None
    for y in range(H):
        if rowink[y] < 0.02:
            run = y if run is None else run
        else:
            if run is not None and y-run > H*0.02: hg.append((run, y))
            run=None
    print(f"横向空白带 {len(hg)} 条: " + ", ".join(f"{g0/H*100:.0f}–{g1/H*100:.0f}%" for g0, g1 in hg[:8]))

    # 图像块：低分辨率密度图，找连通的高密度区
    k = 40
    small = np.zeros((k, k))
    for i in range(k):
        for j in range(k):
            ys = slice(i*H//k, (i+1)*H//k); xs = slice(j*W//k, (j+1)*W//k)
            small[i, j] = ink[ys, xs].mean()
    dense = small > 0.55
    # 连通域
    seen = np.zeros_like(dense, bool); blobs = []
    for i in range(k):
        for j in range(k):
            if dense[i, j] and not seen[i, j]:
                st = [(i, j)]; seen[i, j] = True; cells = []
                while st:
                    ci, cj = st.pop(); cells.append((ci, cj))
                    for di, dj in ((1,0),(-1,0),(0,1),(0,-1)):
                        ni, nj = ci+di, cj+dj
                        if 0 <= ni < k and 0 <= nj < k and dense[ni, nj] and not seen[ni, nj]:
                            seen[ni, nj] = True; st.append((ni, nj))
                if len(cells) >= 3:
                    ys = [c[0] for c in cells]; xs = [c[1] for c in cells]
                    y0, y1 = min(ys), max(ys); x0, x1 = min(xs), max(xs)
                    blobs.append((x0/k, y0/k, (x1-x0+1)/k, (y1-y0+1)/k, len(cells)))
    blobs.sort(key=lambda z: (-z[4]))
    print(f"高密度块（图/色块）{len(blobs)} 个:")
    for x0, y0, w, h, n in blobs[:10]:
        print(f"   x{x0*100:4.0f}% y{y0*100:4.0f}%  w{w*100:4.0f}% h{h*100:4.0f}%  单元{n}  宽高比≈{w*W/(h*H):.2f}")

    # 强调色
    rr, gg, bb = a[:,:,0], a[:,:,1], a[:,:,2]
    red = (rr > 110) & (rr-gg > 45) & (rr-bb > 45)
    print(f"红色像素占比 {red.mean()*100:.2f}%")
    if red.mean() > 0.0004:
        ys, xs = np.where(red)
        print(f"   红元素范围 x{xs.min()/W*100:.0f}–{xs.max()/W*100:.0f}%  y{ys.min()/H*100:.0f}–{ys.max()/H*100:.0f}%")

for p, n in [('/root/.hermes/profiles/yiwen/image_cache/img_cca9757a62d2.png','参考1'),
             ('/root/.hermes/profiles/yiwen/image_cache/img_c03c21f6abb1.png','参考2'),
             ('/root/.hermes/profiles/yiwen/image_cache/img_3ca46648148a.png','参考3')]:
    analyze(p, n)