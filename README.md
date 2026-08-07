# Dimos — portfolio + CV

Personal creative profile: videographer & video editor, working across **companies, creators
and artists**. Separate from the Scrollwise Media business site.

Design: near-black, hot magenta `#FF2E88` + cyan `#00F0FF`, Anton display / Barlow body,
everything on a **128 BPM clock** so the page pulses on the beat. Dark-only by choice.
The CV ships dark (for sending) and light (for printing).

## What's here

| File | What it is |
|---|---|
| `index.html` | The portfolio site. Self-contained apart from `video/` and `img/`. |
| `cv.pdf` | **The CV you send.** One A4 page, dark. |
| `cv-print.pdf` | Same CV, light — for printing. |
| `artifact.html` | The site as one file, for sharing as a link. |
| `src/site.html`, `src/cv.html` | **Edit these**, not the built files. |
| `video/` | The Instagram pieces, web-encoded. ~235 MB. |
| `img/` | Poster frames + YouTube stills + Scrollwise screenshots. |
| `fetch_media.py` | Re-downloads and re-encodes the Instagram media. |

Rebuild after editing:

```bash
cd ~/dimos-portfolio && python3 build.py && python3 pdf.py
```

## How the videos work

**YouTube** — paste the watch or shorts link into `url`. It plays in the lightbox and pulls
its own thumbnail. Nothing else needed.

**Instagram** — Instagram's embed will not play inline and gives no thumbnail, so those
pieces are served from this site instead:

- `video/<id>.mp4` — the film, re-encoded for web (H.264, long edge 1280, faststart)
- `img/<id>.jpg` — a poster frame lifted from that video at the 18% mark

Both are produced by `fetch_media.py`, which uses your logged-in Chrome session to reach
your own posts. To add more Instagram work: add the shortcode to the `IDS` list in
`fetch_media.py`, run it, then add an entry to the arrays in `src/site.html`.

```bash
cd ~/dimos-portfolio && python3 fetch_media.py
```

**A poster you don't like?** Delete that `img/<id>.jpg` and re-run `fetch_media.py` — or just
drop your own still in at the same filename. Your file always wins.

Videos use `preload="none"` and only load when clicked, so page load stays fast.

## The work arrays

Near the bottom of `src/site.html`:

| Array | Section | Holds |
|---|---|---|
| `FILMS` | Films & long form (16:9) | 7 YouTube pieces + Istioploikos |
| `VERTS` | Events, brands & artists (9:16) | 6 Instagram pieces |
| `BH_TALL` / `BH_WIDE` | The Boyhero block | 3 Castings + Confessions + Backstage |
| `SHORTS` | I cut the shorts | 5 shorts each for Orfeas, Fipster, Raw House |

## Still to do

- **`img/boyhero-logo.png`** — drop it in and it replaces the "BH" lockup automatically.
  Instagram blocks the profile image, so I could not fetch it.
- **Your surname** — everything says just "Dimos".
- **Phone number** — not on the CV.
- **Check the shorts I picked.** Five per channel, chosen to be the tamest of what's there.
  Swap any ID in the `SHORTS` object.

## Running it locally

```bash
cd ~/dimos-portfolio && python3 -m http.server 4321
```

## Putting it online

Plain static folder — no framework, no build. Drag it onto
[app.netlify.com/drop](https://app.netlify.com/drop). The `video/` folder makes it ~240 MB,
which is fine for Netlify, Vercel and Cloudflare Pages.

The shared `artifact.html` link blocks outside requests, so YouTube tiles and embeds fall
back to placeholders there. **View it locally or on your own hosting to see it properly.**
