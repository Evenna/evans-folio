import pathlib, re
p = pathlib.Path('/root/evans-folio/index.html')
h = p.read_text()

css = pathlib.Path('/root/evans-folio/frag/page5_mobile.css').read_text()
frag = pathlib.Path('/root/evans-folio/frag/page5_mobile.html').read_text()

assert '图纸页 · 手机端' not in h, 'css already spliced'
assert '05 MOBILE' not in h, 'frag already spliced'

h = h.replace('</style>', css + '\n</style>', 1)
h = h.replace('<!-- ============ 05 HARDWARE ============ -->',
              frag + '\n\n<!-- ============ 06 HARDWARE ============ -->', 1)

# renumber old pages 05->06, 06->07, 07->08  (only inside page bodies: .no and foot spans)
h = h.replace('<div class="no">05 / 07</div>', '<div class="no">06 / 08</div>')
h = h.replace('<div class="no">06 / 07</div>', '<div class="no">07 / 08</div>')
h = h.replace('<div class="no">07 / 07</div>', '<div class="no">08 / 08</div>')
for a, b in [('04 / 07','04 / 08'), ('03 / 07','03 / 08'), ('02 / 07','02 / 08'), ('01 / 07','01 / 08')]:
    h = h.replace(f'<div class="no">{a}</div>', f'<div class="no">{b}</div>')
# foot numbers
h = h.replace('<div class="foot"><span>EVANS · 硬件设计</span><span>05</span></div>',
              '<div class="foot"><span>EVANS · 硬件设计</span><span>06</span></div>')
h = h.replace('<div class="foot"><span>EVANS · 九帧生活 · 十二个命题</span><span>06</span></div>',
              '<div class="foot"><span>EVANS · 九帧生活 · 十二个命题</span><span>07</span></div>')
h = h.replace('<div class="foot"><span>EVANS · 工程实现</span><span>07</span></div>',
              '<div class="foot"><span>EVANS · 工程实现</span><span>08</span></div>')
p.write_text(h)
print('pages:', h.count('class="page'))
print([m for m in re.findall(r'<div class="no">[^<]+</div>', h)])
print([m for m in re.findall(r'<div class="foot">.*?</div>', h)])
print('size', p.stat().st_size)