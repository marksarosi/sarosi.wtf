# sarosi.wtf

The projects landing page at https://sarosi.wtf (also on www.sarosi.wtf).
A single static page: a big wordmark, a ticker, and a bento grid of project tiles.

| Tile | Links to |
| --- | --- |
| Feed the Fish | https://fishtank.sarosi.wtf |
| Cyberstuff | https://cyberstuff.co |
| Keep Truckin' (8-BIT V8) | https://truckin.sarosi.wtf |
| Blank-a-Mole | https://mole.sarosi.wtf |
| Furry Woodland Creature | https://furrywoodlandcreature.com |
| IYNYKYK | https://www.iynykyk.com |

## Files

- `site/index.html`: the whole page (HTML and CSS; no JavaScript).
- `site/img/`: tile artwork.
- `site/*.woff2`: fonts (Space Grotesk, Inter, Silkscreen, Press Start 2P).
- `site/_headers`: security headers for Netlify (strict CSP, no scripts allowed).

## Deploy

Netlify (site `sarosi-home`) is linked to this repo. Every push to `main` goes live on its own,
publishing the `site/` folder with no build step. Don't drag-and-drop uploads in Netlify: the
next push replaces them. `scripts/deploy.py` is a manual fallback.
