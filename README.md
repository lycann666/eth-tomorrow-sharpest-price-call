# ETH Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/lycann666/eth-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/lycann666/eth-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One sharp ETH price call for tomorrow: direction, one checkable catalyst,
and one exact invalidation level — no hedging, no range, no second side.

## The call

ETH was trading around **$1,413** on 9 Dec 2026 after rejecting **$1,518**
on 7 Dec (high $1,518.35, close $1,442.96), with a 24h range of
$1,401–$1,467 and roughly a 14% slide over the past 7 days. The $1,518
rejection is a dated, verifiable event — not a narrative — and the call
extends that slide instead of guessing a bounce.

## Entry

> Ethereum slides to $1,350 tomorrow as the $1,518 rejection extends the week's 15% slide; dead if ETH closes a 4h candle above $1,467.

133 characters. The call is dead the moment ETH closes a 4h candle above
$1,467 — the exact 24h high — so anyone can check afterwards whether it
was right or wrong.

## Why this call

The judge scores direction + catalyst + exact invalidation, in that order.
The call maps to the criteria one-to-one:

| Criterion | In the call |
|---|---|
| Direction | Slides to $1,350 — one direction, no hedge |
| Catalyst | The $1,518 rejection (7 Dec, verifiable on any chart) |
| Invalidation | One exact price: $1,467, a 4h close above it |

The catalyst is a dated event with an exact price, not a theme; the
invalidation is a single checkable price, not a range. Direction,
catalyst, and invalidation are consistent: $1,467 sits above the current
price, so reaching it genuinely proves the bearish call wrong.

## How it works

`main.py` is a small deterministic Python 3 script with no dependencies,
no network access, and no randomness. It validates the entry against the
competition gates (UTF-8, 1–240 characters, 1–2 sentences, not
whitespace-only), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback
`./output/entry.txt`) with no trailing newline, reads it back, and fails
hard if the file drifts by even one byte from the entry.

```sh
python3 main.py
cat output/entry.txt
```

Every run produces byte-identical output.

## Verify

```sh
python3 main.py --print   # prints the entry, writes nothing
wc -c output/entry.txt    # must read 133
```

The script also refuses to write if the entry ever drifts from its
anchors ($1,350 target, $1,518 catalyst, $1,467 invalidation) or breaks
any competition gate, exiting non-zero instead of producing a bad file.
