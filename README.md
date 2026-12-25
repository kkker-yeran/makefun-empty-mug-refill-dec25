# Empty Mug, 3 PM: The Refill Text

[![make.fun · u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kkker-yeran/makefun-empty-mug-refill-dec25/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/kkker-yeran/makefun-empty-mug-refill-dec25/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

A one-line, ASCII-only text message from an empty coffee mug to its owner at 3 PM, politely begging for a refill. Under 159 characters.

> hey. it's me, your mug. empty since 2:47, now it's 3 PM and i'm holding air, regrets, and your entire afternoon together. refill pls?

## Run

```bash
python3 main.py --output /output/entry.txt
```

The `--output` argument is optional and defaults to `/output/entry.txt`. The script asserts the entry is ASCII, a single line, and under 159 characters before writing it and printing it to stdout.
