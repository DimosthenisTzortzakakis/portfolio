#!/usr/bin/env python3
"""Render the CV to PDF (dark for screen/email, light for print).

Needs the local preview server running:
    python3 -m http.server 4321 --directory .
"""
import subprocess, pathlib, sys

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE = "http://localhost:4321/cv.html"
root = pathlib.Path(__file__).parent

# the CV is white by default now, so there is only one render
jobs = [(BASE, "cv.pdf")]

for url, out in jobs:
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=4000",
        f"--print-to-pdf={root/out}", url,
    ], capture_output=True)
    p = root / out
    if not p.exists():
        sys.exit(f"failed to render {out}")
    print(f"{out:16s} {p.stat().st_size/1024:7.1f} KB")

# artifact.html — a single fully self-contained file for sharing as a link.
# The CV is inlined as a data: URI so "Download CV" works with no server.
import base64
pdf_b64 = base64.b64encode((root / "cv.pdf").read_bytes()).decode()
art = (root / "index.html").read_text().replace(
    '"cv.pdf"', f'"data:application/pdf;base64,{pdf_b64}" download="dimos-cv.pdf"')
(root / "artifact.html").write_text(art)
print(f"{'artifact.html':16s} {len(art)/1024:7.1f} KB")
