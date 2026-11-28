#!/usr/bin/env python3
"""Encode the Nov-2026 pieces for the web: full film (lightbox), muted preview
loop (inline autoplay), poster still, plus the hero montage.

    python3 encode_new.py            # everything
    python3 encode_new.py hero       # only the hero montage
"""
import pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).parent
K = "/Volumes/KING 2TB"
PR = "/Volumes/PHILIPS/personal/SEPT/PRIMER"
D = str(pathlib.Path.home() / "Desktop/show/rack")

# id: (source, preview start s, poster at s)
PIECES = {
    "esquire":      (f"{K}/Vasilis Tsilimigras/WHALES/esquired wartisan/ready/MITSIKELI x ESQUIRE.mp4", 8, 12),
    "boyhero-cy":   (f"{K}/ginger boyhero cyprus/READY/boyhero cyprus.mp4", 14, 20),
    "o2-expo":      (f"{K}/O2PRO/NOV/MARATHON/ready day 3/O2PRO - marathon expo.mp4", 0, 1.2),
    "o2-ai1":       (f"{K}/O2PRO/NOV/ai videos/ready/o2pro organic 1.mp4", 0, 2.2),
    "o2-ai2":       (f"{K}/O2PRO/NOV/ai videos/ready/O2pro organic 2..mp4", 0, 2.5),
    "artisan-vogue":(f"{K}/Vasilis Tsilimigras/WHALES/ARTISAN - VIKOS/ready/vogue artisan highlight.mp4", 6, 9),
    "primer-axwell":(f"{PR}/day 2/ready/axwell  .mp4", 2, 4),
    "primer-1":     (f"{PR}/day 2/ready/final.mp4", 1, 3),
    "primer-2":     (f"{PR}/day 2/ready/final_4.mp4", 4, 6),
    "rack-1":       (f"{D}/RACK NEW GOOD RES_1.mp4", 0, 1.5),
    "rack-2":       (f"{D}/RACK NEW GOOD RES_2.mp4", 0, 4),
    "rack-3":       (f"{D}/RACK NEW GOOD RES_3.mp4", 2, 10),
    "rack-4":       (f"{D}/RACK NEW GOOD RES_4.mp4", 0, 2),
    "rack-5":       (f"{D}/intro φορ με .mp4", 0, 3),
    "rack-6":       (f"{D}/2.mp4", 0, 5),
    "rack-intro":   (f"{K}/Rack/video pod/RACK_POD_INTRO_4K_v6.mp4", 3, 6),
    "primer-3":     (f"{PR}/day 2/ready/final_13.mp4", 3, 5),
    "eliton-1":     ("/Volumes/PHILIPS/scrollwise/Eliton/october/ready/eliton 1st kitchen.mp4", 4, 6),
    "eliton-2":     ("/Volumes/PHILIPS/scrollwise/Eliton/october/ready/eliton 2nd kitchen.mp4", 4, 6),
    "eliton-3":     (f"{K}/scrollwise/ELITON/NOV/ready/kitchen 1_1.mp4", 4, 6),
    "eliton-4":     (f"{K}/scrollwise/ELITON/NOV/ready/kitchen 2.mp4", 4, 6),
    "primer-4":     (f"{PR}/day 2/ready/final_3.mp4", 2, 4),
    "primer-5":     (f"{PR}/day 2/ready/final_7.mp4", 2, 4),
    "primer-6":     (f"{PR}/day 2/ready/final_9.mp4", 2, 4),
    "primer-7":     (f"{PR}/day 2/ready/final_10.mp4", 2, 4),
    "primer-8":     (f"{PR}/day 2/ready/final_14.mp4", 2, 4),
    "primer-9":     (f"{PR}/day 2/ready/final_15.mp4", 2, 4),
    "food-kormos":  ("/Volumes/PHILIPS/scrollwise/maron/sept/ready last/kormos cinematic.mp4", 2, 9),
    "food-giouzel": ("/Volumes/PHILIPS/scrollwise/maron/sept/ready/giouzel cinematic reel.mp4", 3, 7),
    "food-lotus":   ("/Volumes/PHILIPS/scrollwise/maron/sept/ready/lotus cinematic reel.mp4", 1, 3),
    "food-brookie": ("/Volumes/PHILIPS/scrollwise/maron/oct/ready/BROOKIE CINEMATIC SLOW MOTION.mp4", 2, 1),
    "food-brookie-a":("/Volumes/PHILIPS/scrollwise/maron/oct/ready more/brookie aesthetic.mp4", 1, 4),
    "food-panetone":("/Volumes/KING 2TB/scrollwise/MARON/nov 2/ready/panetone cinematic.mp4", 4, 9),
    "food-halloween":("/Volumes/PHILIPS/scrollwise/maron/oct/ready more/halloween cake.mp4", 2, 4),
    "food-autumn":  ("/Volumes/PHILIPS/scrollwise/maron/sept/ready 2/MARON BIRTHDAY CAKE AUTUMN.mp4", 2, 4),
}

# hero montage: (source id or path, start, dur, mode)
# mode: "lb" = letterboxed 16:9 (punch in), False = landscape, float = vertical,
# 16:9 band taken at that height (0 top .. 1 bottom)
HERO = [
    (f"{PR}/day1/ready/C2783_2.mp4", 4.3, 1.7, "lb"),   # the A stage, far
    ("rack-5", 0.26, 1.0, False),                      # Fipster, black frames
    ("esquire", 20.6, 0.9, 0.45),
    ("boyhero-cy", 12.2, 0.9, 0.5),
    ("o2-expo", 6.2, 0.9, 0.45),
    ("eliton-1", 12.2, 0.9, 0.55),
    ("rack-2", 8.0, 1.0, False),
    ("artisan-vogue", 16.2, 0.9, 0.5),
    ("eliton-3", 25.0, 0.8, 0.5),
    ("rack-5", 3.2, 1.0, False),
    ("boyhero-cy", 3.0, 0.9, 0.5),
    ("o2-expo", 14.2, 0.9, 0.45),
    ("rack-2", 10.0, 1.1, False),
]


def run(args):
    print(" ".join(a if " " not in a else repr(a) for a in args[:6]), "...")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *args], check=True)


def dims(src):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height", "-of", "csv=p=0", src]).decode().strip()
    w, h = [int(x) for x in out.replace("\n", ",").split(",") if x][:2]
    return w, h


def piece(pid, src, pv, ps):
    w, h = dims(src)
    vert = h > w
    full = "scale=-2:1280" if vert else "scale=1280:-2"
    small = "scale=-2:640" if vert else "scale=640:-2"
    (ROOT / "video").mkdir(exist_ok=True); (ROOT / "prev").mkdir(exist_ok=True)
    run(["-i", src, "-vf", full + ",format=yuv420p", "-c:v", "libx264", "-preset", "slow",
         "-crf", "25", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
         str(ROOT / f"video/{pid}.mp4")])
    run(["-ss", str(pv), "-t", "5", "-i", src, "-an", "-vf", small + ",fps=24,format=yuv420p",
         "-c:v", "libx264", "-preset", "slow", "-crf", "29", "-movflags", "+faststart",
         str(ROOT / f"prev/{pid}.mp4")])
    run(["-ss", str(ps), "-i", src, "-frames:v", "1", "-vf", full, "-q:v", "4",
         str(ROOT / f"img/w-{pid}.jpg")])


def hero():
    parts = []
    for i, (s, st, du, vert) in enumerate(HERO):
        src = PIECES[s][0] if s in PIECES else s
        if vert == "lb":
            crop = "crop=iw*0.74:ih*0.74"
        elif vert is False:
            crop = "crop=min(iw\\,ih*16/9):min(ih\\,iw*9/16)"
        else:
            crop = f"crop=iw:iw*9/16:0:(ih-iw*9/16)*{vert}"
        out = ROOT / f"prev/_h{i}.mp4"
        run(["-ss", str(st), "-t", str(du), "-i", src, "-an", "-vf",
             f"{crop},scale=1280:720,fps=24,setsar=1,format=yuv420p",
             "-c:v", "libx264", "-preset", "slow", "-crf", "20", str(out)])
        parts.append(out)
    lst = ROOT / "prev/_h.txt"
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    # warm, slightly faded print: lifted blacks, gentle desat
    grade = ("eq=saturation=0.78:contrast=1.04,"
             "curves=r='0/0.06 0.5/0.52 1/0.96':g='0/0.05 0.5/0.5 1/0.94':b='0/0.06 0.5/0.46 1/0.88'")
    run(["-f", "concat", "-safe", "0", "-i", str(lst), "-vf", grade + ",format=yuv420p",
         "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-movflags", "+faststart",
         str(ROOT / "video/hero.mp4")])
    run(["-ss", "0.5", "-i", str(ROOT / "video/hero.mp4"), "-frames:v", "1", "-q:v", "4",
         str(ROOT / "img/hero.jpg")])
    for p in parts: p.unlink()
    lst.unlink()


if __name__ == "__main__":
    only = sys.argv[1:]
    if only != ["hero"]:
        for pid, (src, pv, ps) in PIECES.items():
            if not only or any(pid.startswith(o) for o in only):
                piece(pid, src, pv, ps)
    if not only or "hero" in only:
        hero()
    print("done")
