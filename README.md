# PutraBooks Storefront (putrabooks.github.io)

Public storefront, catalogue and buyer-delivery site for PutraBooks, the Carousell
ebook business (`carousell.sg/u/putrabooks`). **969 books listed on Carousell** — 967
active S$1 ebook listings plus 2 sold — all delivered as PDFs after purchase, and
**1,390 books have their own page on this site** (measured 2026-11-12, see [`STATUS.md`](STATUS.md)).

> **Contributing/ops rule of thumb:** see [`REPO-RULES.md`](REPO-RULES.md) — what belongs in this public repo, what never does, and the sale-delivery summary.

## Repository layout

| Path | Purpose |
|---|---|
| `index.html` | Brand landing page |
| `carousell-<series>.html` | Shelf pages: all active Carousell listings, grouped into series |
| `gumroad-*.html`, `kindle-*.html`, `kobo-*.html`, `elevenreader-*.html` | Store redirect pages for other sales channels |
| `books/` | **One page per book (1,390)** — cover, table of contents, buy button, store links, `Book` schema. 772 of them are generated from the series card data and marked `data-page="generated"` |
| `series/` | Series information pages (14) |
| `covers/` | Book cover art (82 PNGs) |
| `samples/` | Free sample PDFs per series, each with a matching QR code (1,303 PDFs, 1,282 QRs) |
| `downloads/<hash>/` | **Buyer delivery folders** — one per book. Only one exists on 2026-11-12; see [`STATUS.md`](STATUS.md) |
| `go/` | Short-link redirect pages |
| `sitemap.xml`, `sitemap-samples.xml`, `robots.txt` | Search engine setup (submitted via IndexNow): 1,177 page URLs and 1,280 sample URLs |
| `track.js` | The analytics beacon: one row per page view, outbound store click and sample download, posted to the Base44 function `trackSiteEvent`. No cookies, no IP stored |
| `tools/` | Builders and auditors: `build_missing_pages.py` (`--report`, `--refresh`), `page_index.json`, `build_sitemap.py`, `build_samples_sitemap.py`, `discovery_v2.py`, `elevenreader_status.py`, `add_tracking.py` (puts the beacon on every page, idempotent), `build_elevenreader_pages.py` (page for any ElevenReader read that lacks one) |
| `REPO-RULES.md` | **Repository rules** — what may/may not be committed here; read before pushing |

## Sample QR codes

Every free sample PDF in `samples/<series>/` has a matching QR code next to it,
named `<book-slug>-sample-qr.png`. Scanning it opens that book's sample PDF
on this site, where it can be read or saved. The QR encodes the exact public
sample URL (ISO standard, error correction M, black on white, RGB mode) and
never changes.

## The QR buyer-delivery system

Every book has a permanent, unguessable download location:

```
https://putrabooks.github.io/downloads/<hash>/<book-slug>.pdf
```

Each book's `downloads/<hash>/` folder contains only `qr.png` — the book's QR code,
pointing at that exact PDF URL. Folder names are random 12-hex values with **no
index, catalog, or book names anywhere on this public site**, so a buyer who scans
their QR can reach only their own book.

The PDF itself is **not** hosted until the book sells.

### When a book sells

The book → hash → URL mapping lives in the private repo
`PutraBooks/ebook-instructions` → `QR-Delivery/` (index CSV, visual catalog, and
the fulfillment runbook `Documents/carousell-order-fulfillment.md`).

1. Look up the book's hash and exact PDF filename in `QR-Delivery/QR-INDEX.csv`.
2. Add the buyer's PDF to `downloads/<hash>/` with that exact filename.
3. Commit and push `main`. The download URL goes live instantly.
4. Send the buyer the folder's `qr.png` in Carousell chat.

### Series inventory (969 books)

| Series | Listings |
|---|---|
| The Deepspace | 186 |
| The Nurone | 164 |
| The Sky and History | 157 |
| The Solar System and Earth | 141 |
| The Archetype Series | 133 |
| The Dark Mysteries (relisted) | 50 |
| Building Infrastructure of Tomorrow | 48 |
| Building of Tomorrow | 40 |
| The Prophets | 23 |
| Building Tomorrow's People | 18 |
| Other singles | 7 |
| Sold (PDFs already live) | 2 |

### Technical notes

- Folder hashes are unique random 12-hex values per book.
- QR codes: ISO standard, error correction level M, black on white, RGB mode.
- The QR for a book never changes; the same QR serves every future buyer of that book.

- `art/the-captain/the-captain-cover.jpg` — The Captain (Avengers-Archetypes #1) cover art, 25 Dec 2026.
