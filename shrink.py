#!/usr/bin/env python3
"""Re-encode video/ to a lighter web tier for hosting.

The lightbox never shows these wider than ~450 CSS px, so a 960px long edge
is still oversampled. Cuts the payload roughly 3x with no visible loss at
playback size.
"""
import subprocess, pathlib
V = pathlib.Path(__file__).parent/"video"
tot_before = tot_after = 0
for f in sorted(V.glob("*.mp4")):
    if f.name.startswith("_"): continue
    tmp = f.with_suffix(".tmp.mp4")
    before = f.stat().st_size
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",str(f),
        "-vf","scale='if(gt(iw,ih),min(960,iw),-2)':'if(gt(iw,ih),-2,min(960,ih))'",
        "-c:v","libx264","-preset","slow","-crf","28","-profile:v","high",
        "-c:a","aac","-b:a","96k","-movflags","+faststart", str(tmp)], check=False)
    if tmp.exists() and tmp.stat().st_size > 10000:
        tmp.replace(f)
    after = f.stat().st_size
    tot_before += before; tot_after += after
    print(f"{f.name:22s} {before/1048576:6.1f} -> {after/1048576:5.1f} MB", flush=True)
print(f"TOTAL {tot_before/1048576:.0f} -> {tot_after/1048576:.0f} MB")
