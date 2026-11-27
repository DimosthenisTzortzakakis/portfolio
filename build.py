#!/usr/bin/env python3
"""Build the shipped HTML from src/.

    python3 build.py

Non-ASCII is escaped so no host's missing charset header can cause mojibake:
HTML parts get numeric entities, <script> parts get \\uXXXX JS escapes (an HTML
entity inside a JS string is NOT decoded and would show up literally).
The optional @@FONTS@@ placeholder is replaced with fonts/fonts.css.
"""
import pathlib, re

root = pathlib.Path(__file__).parent
fonts = (root / "fonts" / "fonts.css").read_text()


def js_escape(s):
    return "".join(c if ord(c) < 128 else
                   ("\\u%04x" % ord(c) if ord(c) < 0x10000 else
                    "".join("\\u%04x" % u for u in
                            (0xD800 + ((ord(c) - 0x10000) >> 10), 0xDC00 + ((ord(c) - 0x10000) & 0x3FF))))
                   for c in s)


def escape(html):
    out, pos = [], 0
    for m in re.finditer(r"(<script\b[^>]*>)(.*?)(</script>)", html, re.S):
        out.append(html[pos:m.start()].encode("ascii", "xmlcharrefreplace").decode())
        out.append(m.group(1) + js_escape(m.group(2)) + m.group(3))
        pos = m.end()
    out.append(html[pos:].encode("ascii", "xmlcharrefreplace").decode())
    return "".join(out)


for src, out in [("src/site.html", "index.html"), ("src/cv.html", "cv.html"),
                 ("src/og.html", "og.html")]:
    p = root / src
    if not p.exists():
        continue
    html = escape(p.read_text().replace("@@FONTS@@", fonts))
    (root / out).write_text(html)
    print(f"{out:14s} {len(html)/1024:7.1f} KB")
