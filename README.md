# Coffee-Ring Fumes

[![make.fun](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![rank](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/heruruben-hub/empty-mug-texts-20261223b/rank.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)
[![reward](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6/heruruben-hub/empty-mug-texts-20261223b/reward.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

A 3 PM text from an empty desk mug running on coffee-ring fumes, warning its
drinker that without a refill they both go down in the meeting.

`main.py` (Python standard library only) validates the 160-character cap and
writes the line to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` or `OUTPUT_DIR` (default `/output`), creating it if
needed.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
