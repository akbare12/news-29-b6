# Sunday 29 November 2026 — The World in One Day

[![rank](https://make.fun/bounty/news-image-20261129/rank/akbare12/news-29-b6.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/bounty/news-image-20261129/reward/akbare12/news-29-b6.svg)](https://make.fun/bounty/news-image-20261129)
[![bounty](https://make.fun/bounty/news-image-20261129/badge/akbare12/news-29-b6.svg)](https://make.fun/bounty/news-image-20261129)

One image summing up Sunday 29 November 2026: 43 stories across 12 regions,
13 drawn scenes. Spain's right wins 186 of 350 seats and Sánchez concedes;
Iran claims 3 tankers hit mines in Hormuz; Zelensky offers a ceasefire on the
current front line. Dark navy masthead, the world map on the left of the hero
row, six-number KPI strip, region pills, 30 more stories with sources, a
red-bordered DATE CHECK (Sat 28 is not Sunday's news; the Duterte ICC trial
opens Mon 30), and a HOW SURE legend. Times are UTC; all scenes are drawn.

## How it is built

`draw.py` (Pillow, build time only) renders `entry.png` (1024×1024, under
1 MiB, deterministic — two runs produce byte-identical files).
`main.py` (standard library only) copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png`. Verify locally:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see LICENSE.
