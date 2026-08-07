import re, base64, urllib.request, os

css = open('css.txt').read()
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

# split into (subset_comment, face_block) pairs
parts = re.findall(r"/\*\s*([a-z-]+)\s*\*/\s*(@font-face\s*\{.*?\})", css, re.S)
want = {("Anton", "400"), ("Barlow", "400"), ("Barlow", "600"),
        ("Barlow Condensed", "500"), ("Barlow Condensed", "600")}

out = []
for subset, block in parts:
    if subset != "latin":
        continue
    fam = re.search(r"font-family:\s*'([^']+)'", block).group(1)
    wt  = re.search(r"font-weight:\s*(\d+)", block).group(1)
    if (fam, wt) not in want:
        continue
    url = re.search(r"url\((https://[^)]+)\)", block).group(1)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = urllib.request.urlopen(req).read()
    b64 = base64.b64encode(data).decode()
    print(f"{fam} {wt}: {len(data)/1024:.1f} KB")
    out.append(
        "@font-face{font-family:'%s';font-style:normal;font-weight:%s;font-display:swap;"
        "src:url(data:font/woff2;base64,%s) format('woff2');}" % (fam, wt, b64)
    )

open('fonts.css', 'w').write("\n".join(out))
print("total fonts.css:", os.path.getsize('fonts.css')/1024, "KB")
