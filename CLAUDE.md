# sarosi.wtf: notes for Claude

The owner's projects landing page. Read README.md for the layout. Ship by pushing to `main`:
Netlify site `sarosi-home` (id `81850f8a-35a5-4e2b-9b68-2cdba4742c9f`) auto-deploys `site/`.
`python3 scripts/deploy.py` is a fallback. Check Netlify's deploy list for manual uploads
before pushing, so nothing gets overwritten. Never ask the owner to paste a token in chat.

## Decisions already made (don't undo without asking)

- Wordmark in Space Grotesk 700; ticker and stickers in Silkscreen / Press Start 2P.
- Tile body text and buttons use the IYNYKYK mono style: system
  `ui-monospace, "SF Mono", Menlo, Consolas, "Courier New", monospace`, uppercase,
  letter-spacing .04em (SF Mono can't be bundled, so it's the system stack).
- Cyberstuff tile is the "Workshop" design: hazard tapes ("CAUTION: SHARP ANGLES",
  "MADE FROM A CYBERTRUCK"), logo + cut-out dustpan, black body with yellow button.
- IYNYKYK tile: full width at the bottom, white, crewneck photo, line
  "The sweatshirt for people who get it." and "CREWNECK · $60 · XS–XXL".
- The page has no JavaScript; `_headers` sets `script-src 'none'`.

## Owner preferences

Show stills or mock-ups before building visual changes. Keep explanations plain
(the owner isn't a developer). Say clearly what was only tested in a simulated browser.
