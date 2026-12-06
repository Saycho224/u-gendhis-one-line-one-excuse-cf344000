[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Saycho224/u-gendhis-one-line-one-excuse-cf344000/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/Saycho224/u-gendhis-one-line-one-excuse-cf344000/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

# One Line, One Excuse

One original one-line excuse for why a game studio delayed its biggest game yet again, for make.fun's [One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000) bounty.

> We're delaying the game again because QA finally finished it and won't let anyone else touch their perfect save.

The joke: QA — the people paid to break the game — finally beat it, and now they guard their perfect save file like a dragon hoarding gold, so the studio can't ship the thing its own testers won't let go of.

## How it works

`main.py` (Python standard library only) reads `entry.txt` shipped in this repository and writes it unchanged to `$MAKEFUN_OUTPUT_DIR/entry.txt`, verifying the length (1–200 characters), that it is a single line, and that the written file's SHA-256 matches the source.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
