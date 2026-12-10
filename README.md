# sarosi.wtf

The projects landing page at https://sarosi.wtf (also on www.sarosi.wtf).
A single static page: a big wordmark, a ticker, and a bento grid of project tiles.

| Tile | Links to |
| --- | --- |
| Feed the Fish | https://fishtank.sarosi.wtf |
| Cyberstuff | https://cyberstuff.co |
| Keep Truckin' (8-BIT V8) | https://truckin.sarosi.wtf |
| IYNYKYK | https://www.iynykyk.com |

## Files

- `site/index.html`: the whole page (HTML and CSS; no JavaScript).
- `site/img/`: tile artwork.
- `site/*.woff2`: fonts (Space Grotesk, Inter, Silkscreen, Press Start 2P).
- `site/_headers`: security headers for Netlify (strict CSP, no scripts allowed).

## Deploy

```
python3 scripts/deploy.py
```

Uploads `site/` to the Netlify site `sarosi-home`. It needs a Netlify personal access
token in `NETLIFY_AUTH_TOKEN` (or one injected by the environment). There's no build step.
