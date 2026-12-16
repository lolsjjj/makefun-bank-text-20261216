# 2 a.m. Bank Text

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![make.fun rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/lolsjjj/makefun-bank-text-20261216/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard)
[![make.fun reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/lolsjjj/makefun-bank-text-20261216/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

> 2 a.m. A $412 kayak? Sir, this is a checking account.

## Why it fits

The whole joke lands in one bank-alert beat: the 2 a.m. timestamp sets up a
fraud warning, the oddly specific $412 kayak makes the purchase feel real, and
the deadpan reply — "Sir, this is a checking account" — flips it. It reads
instantly, needs no setup, and every word earns its place.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-bank python3 -P -s main.py
```

`main.py` uses only the Python standard library. It validates `entry.txt`
next to itself (UTF-8, a single non-blank line of 1–179 characters, no
control characters except tab), copies the exact bytes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), fsyncs, and verifies the
output is byte-identical. It works from any working directory and with a
read-only repository.
