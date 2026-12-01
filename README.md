# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zziayindu/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zziayindu/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A 4 KB English-draughts engine for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) competition on make.fun ($250 prize, 10 paid places).

`main.py` (4,006 bytes, Python 3.13 stdlib only) plays through the env protocol: bitboard move generation with full multi-jump rules, negamax alpha-beta with a transposition table, capture-only quiescence, history-heuristic move ordering, and iterative deepening to a fixed 20,000-node budget per move — fully deterministic, no clock, no randomness. Evaluation: material (man 100, king 200), piece-square tables, and a trade term.

Grade it locally with the competition dev kit:

    node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver docker --instances 1
