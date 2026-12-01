# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun · rank](https://make.fun/badge/tiny-checkers-01-run-20261201/arifsaputra03/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![make.fun · reward](https://make.fun/badge/tiny-checkers-01-run-20261201/arifsaputra03/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` (4,094 bytes) is a bitboard checkers engine in standard-library Python only: alpha-beta search with a transposition table, killer and history move ordering, quiescence through forced captures, and iterative deepening to a fixed 4,000-node budget per move — never a clock, so a replay plays the same moves. It talks to the env at `MAKEFUN_ENV_URL` and plays every game of the trial through it.
