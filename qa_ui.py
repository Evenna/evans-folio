#!/usr/bin/env python3
"""Vision QA of generated UI screens. usage: python3 qa_ui.py <img...>"""
import base64, io, sys, json
import yaml, requests
from PIL import Image

CFG = yaml.safe_load(open('/root/.hermes/profiles/yiwen/config.yaml'))
BASE = CFG['model']['base_url'].rstrip('/')
KEY = CFG['model']['api_key']

Q = """你是一位严格的移动端 UI 设计总监。看这张手机界面截图，用中文回答，务实、具体、不要客套：
1) 逐条转录画面上所有可见文字（原文照抄，包括数字、标点）。如果有错字、缺笔、假汉字、乱码，明确指出是哪一处。
2) 版式：主标题/大数字/小字/半透明块/底部图标，各自是否清晰成立？有没有出现阴影卡片、彩色渐变图标、发光描边、大圆角面板（这些一律算缺陷）。
3) 一句话给分（1-10）和最重要的一条问题。
不要超过 220 字。"""


def ask(path):
    im = Image.open(path).convert('RGB')
    im.thumbnail((900, 1400))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=88)
    uri = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    r = requests.post(f'{BASE}/chat/completions', headers={'Authorization': f'Bearer {KEY}'},
                      json={'model': CFG['model']['default'], 'max_tokens': 700,
                            'messages': [{'role': 'user', 'content': [
                                {'type': 'text', 'text': Q},
                                {'type': 'image_url', 'image_url': {'url': uri}}]}]},
                      timeout=240)
    if r.status_code != 200:
        return f'HTTP {r.status_code} {r.text[:200]}'
    m=r.json()['choices'][0]['message']; return m.get('content') or m.get('reasoning_content','')[-800:]


for p in sys.argv[1:]:
    print('=' * 20, p)
    print(ask(p), flush=True)