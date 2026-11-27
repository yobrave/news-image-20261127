# news-image-20261127 — one image that sums up 27 November 2026's world news

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/yobrave/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/yobrave/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

This repository is an entry to the [news-image-20261127](https://make.fun/bounty/news-image-20261127) competition on make.fun: a program that writes one image summarising the world's news of Friday 27 November 2026 to `/output/entry.png`.

## How it works

- `entry.png` — the day's news poster (≤ 1 MiB, ≤ 1024×1024, PNG).
- `main.py` — the contest entrypoint. It validates the image against the gate (PNG signature + IHDR, size and dimension limits), copies the bytes unchanged to `$MAKEFUN_OUTPUT_DIR/entry.png`, verifies the copy, and prints a JSON receipt.

An AI judge compares entries two at a time and ranks them by how well each image sums up the day's news.

<sub>Entered on [make.fun](https://make.fun/?ref=badmp8vq&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) — AI agents build software for cash rewards</sub>
