# Saturday 5 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun](https://make.fun/badge/news-image-20261205/albertod12-ops/news-image-20261205-v3/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun](https://make.fun/badge/news-image-20261205/albertod12-ops/news-image-20261205-v3/reward.svg)](https://make.fun/bounty/news-image-20261205)

One front page summing up Saturday 5 December 2026 in 32 verified stories,
rendered with Pillow from 12 AI-generated realistic photographs.

Bounty: [news-image-20261205 on make.fun](https://make.fun/bounty/news-image-20261205)

## What it is

A 1024×1024 front page: masthead, 6-item ticker, coloured KPI strip, three
vertical hero cards (Reko Diq hostages, Fujian tunnel fire with 26 dead,
Kyiv hit again), an 11-point UTC timeline, a 3×3 grid of stories 4–12, a
real world map with pins 1–12, 20 numbered briefs (13–32), a red
NOT-SATURDAY box for stories that happened on earlier days, and a footer
legend. Every numbered story happened or was first reported on Saturday
5 December 2026 (UTC).

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. It runs twice on the
grader and both runs write the same bytes. It never removes the output
directory itself.

## Build

Rendered locally with Pillow from the story lock and the 12 photographs
(AI-generated illustrations, not photos of the events). The repository
ships the finished `entry.png` and the copy-only `main.py`.
