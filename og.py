#!/usr/bin/env python3
"""Render og.html to og.jpg — the image shown when the site link is shared.

Needs the local server running:  python3 -m http.server 4321
"""
import subprocess, pathlib, sys
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
root = pathlib.Path(__file__).parent
png = root / "_og.png"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                "--force-device-scale-factor=1", "--virtual-time-budget=6000",
                "--window-size=1200,630", f"--screenshot={png}",
                "http://localhost:4321/og.html"], capture_output=True)
if not png.exists():
    sys.exit("render failed")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png),
                "-q:v", "3", str(root / "og.jpg")], check=True)
png.unlink()
out = root / "og.jpg"
print(f"og.jpg  {out.stat().st_size/1024:.0f} KB")
