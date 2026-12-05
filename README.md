# Saturday 5 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun](https://make.fun/badge/news-image-20261205/albertod12-ops/news-image-20261205-v3/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![make.fun](https://make.fun/badge/news-image-20261205/albertod12-ops/news-image-20261205-v3/reward.svg)](https://make.fun/bounty/news-image-20261205)

One front page summing up Saturday 5 December 2026 in 38 verified stories,
rendered with Pillow from 12 AI-generated realistic photographs.

Bounty: [news-image-20261205 on make.fun](https://make.fun/bounty/news-image-20261205)

## What it is

A 1024×1024 front page: masthead, 6-item ticker, coloured KPI strip, three
vertical hero cards (Reko Diq hostages, Kyiv struck again, Bitcoin crashes to
$41,541), a 10-point UTC timeline, a 3×3 grid of stories 4–12, a real world
map with pins 1–12, 26 numbered briefs (13–38), a red NOT-SATURDAY box for
stories that happened on earlier days, and a footer legend. Every numbered
story happened or was first reported on Saturday 5 December 2026 (UTC);
the story lock with sources and figures is in `STORY-LOCK-v3.md`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. It runs twice on the
grader and both runs write the same bytes. It never removes the output
directory itself.

## Build

`render05v3.py` draws `staging-v3/entry.png` from the story lock and the
12 photographs in `staging-v3/assets/` (AI-generated illustrations, not
photos of the events). Re-running it reproduces the same bytes.
`gate05v3.py` checks the entry: PNG limits, story count, determinism,
and the §13 bind-mount test for `main.py`.
