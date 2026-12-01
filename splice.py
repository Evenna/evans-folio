import re, sys, os

IDX = "/root/evans-folio/index.html"
FRAG = "/root/evans-folio/frag"

def splice(num, page_file, extra=None):
    html = open(IDX).read()
    tag = f"<!-- ============ {num:02d} "
    start = html.index(tag)
    nxt = num + 1
    end = html.index(f"<!-- ============ {nxt:02d} ", start) if nxt <= 7 else html.index("</body>", start)
    body = open(os.path.join(FRAG, page_file)).read()
    if extra:
        for k, v in extra.items():
            body = body.replace(k, open(os.path.join(FRAG, v)).read())
    body = body.rstrip() + "\n\n"
    html = html[:start] + body + html[end:]
    open(IDX, "w").write(html)
    print(f"spliced page {num} from {page_file} ({len(body)} bytes)")

if __name__ == "__main__":
    num = int(sys.argv[1])
    splice(num, sys.argv[2], {"RADAR": "svg_findings.html", "ISO": "iso_wall.html", "RING": "svg_layers.html", "DOADEV": "doa.html"})