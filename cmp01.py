#!/usr/bin/env python3
"""Compare a candidate UI screen against the approved screen 01 with qwen3-vl.
usage: python3 cmp01.py ref.png cand1.png cand2.png ...
"""
import base64, io, sys, json
import yaml, requests
from PIL import Image
from concurrent.futures import ThreadPoolExecutor

CFG = yaml.safe_load(open('/root/.hermes/profiles/yiwen/config.yaml'))
BASE = CFG['model']['base_url'].rstrip('/')
KEY = CFG['model']['api_key']
MODEL = 'qwen3-vl-235b-a22b-instruct'

Q = """第一张是已定稿的同产品首页（基准），后面每张是同一 App 的候选界面。
对每张候选回答，中文，每张不超过 90 字：
1) 与基准是否同一套设计语言（配色/字体/光照/底部四个 tab 高度/圆角）；
2) 画面里的圆形元素（球形光点、圆环、圆形按钮、头像）是不是正的圆，有没有变椭圆；
3) 有没有错字、假字、乱码或半截文字；
4) 一句：留还是弃。
"""


def enc(p, px=(760, 1140)):
    im = Image.open(p).convert('RGB')
    im.thumbnail(px)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def ask(ref, cand):
    content = [{'type': 'text', 'text': Q},
               {'type': 'image_url', 'image_url': {'url': enc(ref)}},
               {'type': 'image_url', 'image_url': {'url': enc(cand)}}]
    r = requests.post(f'{BASE}/chat/completions', headers={'Authorization': f'Bearer {KEY}'},
                      json={'model': MODEL, 'max_tokens': 500,
                            'messages': [{'role': 'user', 'content': content}]}, timeout=300)
    if r.status_code != 200:
        return f'HTTP {r.status_code} {r.text[:160]}'
    m = r.json()['choices'][0]['message']
    return m.get('content') or (m.get('reasoning_content') or '')[-600:]


ref = sys.argv[1]
with ThreadPoolExecutor(max_workers=4) as ex:
    for p, out in zip(sys.argv[2:], ex.map(lambda c: ask(ref, c), sys.argv[2:])):
        print('=' * 16, p)
        print(out, flush=True)