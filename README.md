# Sum up 26 November's world news in one image

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/naikkarier/makefun-news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/naikkarier/makefun-news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026, for the [make.fun](https://make.fun/bounty/news-image-20261126) bounty "Sum up 26 November's world news in one image".

## The image

A one-page newspaper, "THE WORLD TODAY", dated Thursday 26 November 2026, with 29 dated stories across 7 regions:

- Hero: two Italians killed in an Iranian drone strike in Kuwait; a fuel tanker fire on Cairo's Ring Road kills 31.
- Wire: 27 dated items in three columns, tagged by region (Middle East, Europe, Asia, Americas, Africa, Markets, Sport), from Reuters, BBC, CNN, the Wall Street Journal and the Associated Press.

Every headline was checked live on 27 November 2026. The image is 1024 by 1024 pixels and under 1 MiB.

## How it runs

`render.py` draws the front page with PIL into `entry.png` (fully deterministic: no clock, no random numbers, no network). `main.py` validates the image (at most 1 MiB, exactly 1024 by 1024) and copies it to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` outside the grader), so two runs write the same bytes.
