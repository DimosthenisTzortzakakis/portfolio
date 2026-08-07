#!/usr/bin/env python3
"""Inline the embedded webfonts into the shipped HTML.

Sources live in src/ and use an @@FONTS@@ placeholder so they stay editable
(the built files carry ~96 KB of base64 font data). Run this after any edit:

    python3 build.py
"""
import pathlib

root = pathlib.Path(__file__).parent
fonts = (root / "fonts" / "fonts.css").read_text()

for src, out in [("src/site.html", "index.html"), ("src/cv.html", "cv.html"),
                 ("src/og.html", "og.html")]:
    p = root / src
    if not p.exists():
        continue
    html = p.read_text().replace("@@FONTS@@", fonts)
    # Escape every non-ASCII char to a numeric entity. The page then renders
    # identically no matter what charset the host declares (python's
    # http.server and some CDNs send none) — no mojibake, ever.
    html = html.encode("ascii", "xmlcharrefreplace").decode("ascii")
    (root / out).write_text(html)
    print(f"{out:14s} {len(html)/1024:7.1f} KB")
