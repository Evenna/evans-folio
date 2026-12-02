import re, pathlib

idx = pathlib.Path('/root/evans-folio/index.html')
css = pathlib.Path('/root/evans-folio/frag/p5v3.css').read_text()
html = pathlib.Path('/root/evans-folio/frag/p5v3.html').read_text()

s = idx.read_text()
# 1. remove old p5v3 css if present
s = re.sub(r"/\* ===== p5 v3 · 图纸页 ===== \*/.*?(?=</style>)", "", s, flags=re.S)
# 2. insert css before </style>
s = s.replace("</style>", css + "\n</style>", 1)
# 3. replace section 05
start = s.index("<!-- ============ 05 MOBILE ============ -->")
end = s.index("<!-- ============ 06 HARDWARE ============ -->")
s = s[:start] + html + "\n\n" + s[end:]
# 4. grid more visible
s = s.replace("linear-gradient(to right,rgba(20,18,14,.05) 1px,transparent 1px),\n                     linear-gradient(to bottom,rgba(20,18,14,.05) 1px,transparent 1px);\n    background-size:5mm 5mm}",
 "linear-gradient(to right,rgba(20,18,14,.075) 1px,transparent 1px),\n                     linear-gradient(to bottom,rgba(20,18,14,.075) 1px,transparent 1px),\n                     linear-gradient(to right,rgba(20,18,14,.10) 1px,transparent 1px),\n                     linear-gradient(to bottom,rgba(20,18,14,.10) 1px,transparent 1px);\n    background-size:5mm 5mm,5mm 5mm,25mm 25mm,25mm 25mm}")
idx.write_text(s)
print('ok', len(s))