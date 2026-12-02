import pathlib, re, sys
v = sys.argv[1] if len(sys.argv) > 1 else 'p5v5'
idx = pathlib.Path('/root/evans-folio/index.html'); s = idx.read_text()
css = pathlib.Path(f'/root/evans-folio/frag/{v}.css').read_text()
html = pathlib.Path(f'/root/evans-folio/frag/{v}.html').read_text()
s = re.sub(r"/\* ===== p5 v\d · [^\n]*===== \*/.*?(?=</style>)", "", s, flags=re.S)
s = s.replace("</style>", css + "\n</style>", 1)
a = s.index("<!-- ============ 05 MOBILE ============ -->")
b = s.index("<!-- ============ 06 HARDWARE ============ -->")
idx.write_text(s[:a] + html + "\n\n" + s[b:])
print('spliced', v)
