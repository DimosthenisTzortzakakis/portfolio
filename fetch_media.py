#!/usr/bin/env python3
"""Pull the Instagram pieces down as local files.

Instagram's embed no longer plays inline or exposes a thumbnail, so the site
serves its own copies instead: a web-encoded mp4 plus a poster frame pulled
from the video itself. Uses the logged-in Chrome session (these are Dimos'
own posts). Re-run only when the list below changes.
"""
import json, subprocess, pathlib, sys

ROOT = pathlib.Path(__file__).parent
VID, IMG = ROOT/"video", ROOT/"img"
VID.mkdir(exist_ok=True); IMG.mkdir(exist_ok=True)

IDS = ["DYppevhCr8f","DXop-1qjCE7","DX86ZFNMNrD","DYR7cizs-YC","DZU97fMCado",
       "Dbs1KiusXM1","DbdsosOCgti","DZ7D-jpotSi","DQjMbTYjUDr","DU_PWlvDS8-",
       "DTP7yNRiCbz","DZ7yqXiKgoa"]
POSTS = {"DYppevhCr8f","DbdsosOCgti","DZ7D-jpotSi","DZ7yqXiKgoa"}   # /p/ not /reel/

def url(i): return f"https://www.instagram.com/{'p' if i in POSTS else 'reel'}/{i}/"

meta = {}
for i in IDS:
    raw = VID/f"_raw_{i}.mp4"
    out = VID/f"{i}.mp4"
    if not out.exists():
        if not raw.exists():
            print(f"↓ {i}", flush=True)
            r = subprocess.run(["yt-dlp","--cookies-from-browser","chrome","--no-warnings",
                                "--socket-timeout","30","-f","mp4","-o",str(raw), url(i)],
                               capture_output=True, text=True)
            if r.returncode or not raw.exists():
                print(f"  FAILED {i}: {r.stderr.strip()[-160:]}", flush=True); continue
        # web encode: cap long edge at 1280, CRF 26, faststart for instant play
        print(f"⚙ encoding {i}", flush=True)
        subprocess.run(["ffmpeg","-loglevel","error","-y","-i",str(raw),
            "-vf","scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))'",
            "-c:v","libx264","-preset","medium","-crf","26","-profile:v","high",
            "-c:a","aac","-b:a","128k","-movflags","+faststart", str(out)], check=False)
    # poster frame at 18% in — past any black lead-in
    poster = IMG/f"{i}.jpg"
    if out.exists() and not poster.exists():
        d = subprocess.run(["ffprobe","-v","quiet","-show_entries","format=duration",
                            "-of","csv=p=0",str(out)],capture_output=True,text=True).stdout.strip()
        try: t = max(0.5, float(d)*0.18)
        except ValueError: t = 1.0
        subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(t),"-i",str(out),
                        "-frames:v","1","-vf","scale='min(900,iw)':-2","-q:v","4",
                        str(poster)], check=False)
    if out.exists():
        p = subprocess.run(["ffprobe","-v","quiet","-select_streams","v:0",
             "-show_entries","stream=width,height","-of","csv=p=0",str(out)],
             capture_output=True,text=True).stdout.strip().split(",")
        meta[i] = {"w":int(p[0]),"h":int(p[1]),
                   "mb":round(out.stat().st_size/1048576,1)}
        print(f"✓ {i}  {p[0]}x{p[1]}  {meta[i]['mb']}MB", flush=True)

for f in VID.glob("_raw_*"): f.unlink()
json.dump(meta, open(ROOT/"media.json","w"), indent=1)
print("TOTAL MB:", round(sum(m["mb"] for m in meta.values()),1))
