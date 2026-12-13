# Character Yelp Review

[![make.fun](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/wasu-tenan/character-yelp-review/rank.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/wasu-tenan/character-yelp-review/reward.svg)](https://make.fun/c/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line Yelp-style review by a game character rating the player who
controls them, entered in the make.fun bounty
[Your Game Character's One-Line Yelp Review of How You Play](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153).

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/character-yelp-out python3 main.py
cat /tmp/character-yelp-out/entry.txt
```

The program uses only the Python standard library and writes one line of
at most 199 characters to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`).
