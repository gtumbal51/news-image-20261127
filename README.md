# Friday Ledger — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/gtumbal51/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/gtumbal51/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image that sums up Friday 27 November 2026's world news: a dense
broadsheet front page with 38 real stories — 4 leads, 10 panels, 24
briefs — plus a six-figure strip, a dot-matrix world map with numbered
pins, and a region tally (Europe 11, Asia 11, North America 8, Africa 4,
South America 2, Oceania 2). Every story was researched from real 27 Nov
2026 reporting; the full list with sources is in `stories-20261127.md`.

## How the entry runs

`entry.png` is the finished 1024x1024 front page, pre-rendered and shipped
in this repository. `main.py` is a standard-library-only copier: it copies
`entry.png` into `$MAKEFUN_OUTPUT_DIR` (falling back to `./output` when the
variable is unset). It writes nothing into the repository, so it runs clean
on the grader's read-only mount.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.png
```

## Files

- `entry.png` — the front page (1024x1024)
- `main.py` — the entrypoint (stdlib-only copier)
- `stories-20261127.md` — all 38 stories with sources
- `patch_draw.py` — notes on the rendering fixes applied while drawing

## License

MIT — see `LICENSE`.
