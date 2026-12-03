#!/usr/bin/env python3
"""Generate Evans companion app UI screens with gpt-image-2 via the Venus gateway.

usage: python3 gen_ui.py <name> <promptfile> [--refs r2,r4] [--size 1024x1536] [--n 3]
Writes /root/evans-folio/gen/<name>_<i>.png
"""
import base64, io, json, sys, os, time
from concurrent.futures import ThreadPoolExecutor
import yaml, requests
from PIL import Image

CFG = yaml.safe_load(open('/root/.hermes/profiles/yiwen/config.yaml'))
BASE = CFG['model']['base_url'].rstrip('/')
KEY = CFG['model']['api_key']
OUT = '/root/evans-folio/gen'
os.makedirs(OUT, exist_ok=True)
REFDIR = '/root/evans-folio/refs/p5ui'


def png_of(ref):
    if ref.endswith(('.png', '.jpg', '.jpeg', '.webp')) or '/' in ref:
        p = ref if ref.startswith('/') else os.path.join('/root/evans-folio', ref)
        im = Image.open(p).convert('RGB')
    else:
        p = os.path.join(REFDIR, ref + '.webp')
        im = Image.open(p).convert('RGB')
    b = io.BytesIO()
    im.save(b, 'PNG')
    return (os.path.basename(p).rsplit('.', 1)[0] + '.png', b.getvalue(), 'image/png')


MODEL = 'gpt-image-2.6-flare'  # newest usable image model on Venus (2026-12-04); ~¥0.48/img vs gpt-image-2 ¥1.35


def one(i, name, prompt, refs, size, quality='high', model=MODEL):
    t0 = time.time()
    files = [('image[]', png_of(r)) for r in refs]
    data = {'model': model, 'prompt': prompt, 'size': size, 'n': '1', 'quality': quality}
    r = requests.post(f'{BASE}/images/edits', headers={'Authorization': f'Bearer {KEY}'},
                      data=data, files=files, timeout=420)
    dt = time.time() - t0
    if r.status_code != 200:
        return i, None, f'HTTP {r.status_code} {r.text[:400]}', dt
    j = r.json()
    u = j.get('usage') or {}
    log = f"{OUT}/usage.log"
    with open(log, 'a') as fh:
        fh.write(f"{name}_{i} {model} {size} {quality} in={u.get('input_tokens')} "
                 f"in_img={u.get('input_tokens_details',{}).get('image_tokens')} out={u.get('output_tokens')}\n")
    d = j['data'][0]
    if d.get('b64_json'):
        raw = base64.b64decode(d['b64_json'])
    else:
        raw = requests.get(d['url'], timeout=120).content
    path = f'{OUT}/{name}_{i}.png'
    open(path, 'wb').write(raw)
    return i, path, f'{len(raw)}B', dt


def main():
    name, pf = sys.argv[1], sys.argv[2]
    refs, size, n, model = ['r2', 'r4'], '1024x1536', 3, MODEL
    a = sys.argv[3:]
    if '--model' in a:
        model = a[a.index('--model') + 1]
    if '--refs' in a:
        refs = a[a.index('--refs') + 1].split(',')
    if '--size' in a:
        size = a[a.index('--size') + 1]
    if '--n' in a:
        n = int(a[a.index('--n') + 1])
    prompt = open(pf).read().strip()
    with ThreadPoolExecutor(max_workers=n) as ex:
        futs = [ex.submit(one, i, name, prompt, refs, size, 'high', model) for i in range(n)]
        for f in futs:
            print(*f.result(), flush=True)


if __name__ == '__main__':
    main()