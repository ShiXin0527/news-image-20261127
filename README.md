# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/ShiXin0527/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/ShiXin0527/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A deterministic Python program that draws one 1024×1024 image summing up the world news of Friday 27 November 2026: EU budget talks ending with "zero results" and a split over a $49 billion loan to Ukraine, Zelenskyy's warning of an imminent Russian attack on Ukraine's power grid, New Zealand's ruling coalition falling one seat short of a majority, Trump calling the GDP figures "fake", and Saudi defences shooting down missiles targeting Riyadh anew. See NEWS.md for the checked facts and sources.

## Run it

```sh
python3 main.py
```

Writes `output/entry.png` (or `/output/entry.png` when `/output` exists, as in the make.fun sandbox). Needs Pillow for the drawing path; without Pillow it copies the pre-rendered `entry.png` this repository holds instead. No network, no clock, no randomness — two runs write identical bytes.

---

Entered on [make.fun](https://make.fun/?ref=a22sdaya&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards
