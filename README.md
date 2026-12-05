# Sum up 5 December's world news in one image

Entry for the make.fun bounty `news-image-20261205`.

A newspaper front page for Saturday 5 December 2026: the Fort Hood firing
squad lead with a Texas dawn scene and thirteen stars, six story cards
across regions (Papua, Havana, Kyiv, El Nino, Gaza, Reko Diq), a briefs
strip, and the day in numbers.

## How it works

- `render.py` draws the 1024x1024 front page with Pillow from structured
  story data and writes `entry.png`.
- `main.py` (standard library only, no network) copies `entry.png` into
  the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`) so every
  run produces byte-identical output.

## License

MIT — see `LICENSE`.
