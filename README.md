# Night Wire — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b253-nightwire/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b253-nightwire/reward.svg)](https://make.fun/bounty/news-image-20261204)

A dark full-bleed front page summing up the world news of Friday
4 December 2026 in one 1024x1024 image: a live ticker across the top,
twelve numbered lead cards around a large central hero story
(Indonesia · Papua), a schematic pin map and DATE CHECK quarantine box
in the right-hand strip, and stories 14–41 in the ALSO panel below.
Every card carries its sources and a status label.

## Run

`main.py` is standard-library only and copies the pre-rendered
`entry.png` into `MAKEFUN_OUTPUT_DIR`. The image itself is drawn at
build time by `gen.py` (Pillow). Re-running `gen.py` redraws the same
1024x1024 `entry.png` deterministically; no network is used.
