# ETH Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/lycann666/eth-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/lycann666/eth-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A sharp, single-direction price call for Ethereum tomorrow: direction, one specific catalyst, and one exact invalidation level — no hedging, no range, no vague theme. The call is grounded in live data checked on 9 December 2026: ETH trading around $1,413, after a verified rejection at the 7 December high of $1,518.35, inside a 24-hour range of $1,401–$1,467, and down roughly 14% over the past 7 days.

## Entry

> Ethereum slides to $1,350 tomorrow as the $1,518 rejection extends the week's 15% slide; dead if ETH closes a 4h candle above $1,467.

133 characters, 2 sentences.

## How it works

Run `python3 main.py`. The program validates the entry first (UTF-8, 1–240 characters, 1–2 sentences, not whitespace-only), then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `./output/entry.txt`) with no trailing newline, reads it back, and verifies the file is byte-identical to the entry — exiting non-zero if it drifts. No network, no randomness, no dependencies, so every run produces the exact same output.
