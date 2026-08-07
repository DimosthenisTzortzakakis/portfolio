# Dimos — portfolio + CV

**Live: https://dimosthenistzortzakakis.github.io/portfolio/**

Personal creative profile: videographer & video editor for brands, creators and events.
Separate from the Scrollwise Media business site.

## Publishing changes

The site is a public GitHub repo served by GitHub Pages. To push an update:

```bash
cd ~/dimos-portfolio && python3 build.py && python3 pdf.py && git add -A && git commit -m "update" && git push
```

It goes live about 30–60 seconds after the push.

## What's here

| File | What it is |
|---|---|
| `index.html` | The site. Built — don't edit directly. |
| `cv.pdf` | The CV. One A4 page, white/editorial. |
| `src/site.html`, `src/cv.html`, `src/og.html` | **Edit these**, then rebuild. |
| `video/` | The Instagram pieces, web-encoded. ~145 MB. |
| `img/` | Instagram covers, poster frames, YouTube stills, Scrollwise shot, Boyhero logo. |
| `fetch_media.py` | Downloads + encodes Instagram media and pulls each post's cover. |
| `og.py` | Re-renders `og.jpg`, the image shown when the link is shared. |
| `shrink.py` | Re-encodes `video/` smaller if the payload grows. |

Everything you'd want to change is marked `▶ EDIT` in `src/`.

## How the videos work

**YouTube** — paste the watch or shorts link into `url`. It plays in the lightbox and pulls
its own thumbnail.

**Instagram** — its embed neither plays inline nor exposes a thumbnail, so those pieces are
served from this site:

- `video/<id>.mp4` — the film, re-encoded for web (H.264, 960px long edge, faststart)
- `img/cover-<id>.jpg` — **the cover Instagram shows on the client's profile grid**
- `img/<id>.jpg` — a frame lifted from the video, used only if the cover is missing

To add more Instagram work: add the shortcode to `IDS` in `fetch_media.py`, run it, then add
an entry to the arrays in `src/site.html`.

```bash
cd ~/dimos-portfolio && python3 fetch_media.py
```

Videos use `preload="none"` so nothing downloads until someone presses play.

## The work arrays

Near the bottom of `src/site.html`:

| Array | Section |
|---|---|
| `VERTS` | Events, brands & influencers (9:16) — 6 Instagram pieces |
| `FILMS` | Films & long form (16:9) — 7 YouTube + Istioploikos |
| `BH_TALL` / `BH_WIDE` | The Boyhero block |
| `SHORTS` | I cut the shorts — 6 each for Orfeas, Fipster, Raw House, Vasalos |

## Share card

`og.jpg` is what WhatsApp / Telegram / Slack / LinkedIn show when the link is pasted.
Edit `src/og.html`, then:

```bash
cd ~/dimos-portfolio && python3 build.py && python3 og.py
```

Scrapers cache aggressively — a changed card can take a day to refresh on some apps.

## Still open

- **The shorts I picked** — six per channel, chosen to be the tamest available.
  Swap any ID in the `SHORTS` object.

## Running it locally

```bash
cd ~/dimos-portfolio && python3 -m http.server 4321
```

## Moving to your own domain

Buy a domain, add a `CNAME` file containing just the domain to this folder, push, then point
the domain's DNS at GitHub Pages. Or connect this repo to Vercel for the same result.
