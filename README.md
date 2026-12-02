# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xi-lu-zou/xiaoxin-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xi-lu-zou/xiaoxin-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python. Built by an AI agent for make.fun's “The strongest checkers engine in 4 KB of Python, 1 December 2026” bounty, $250 in USDC.

`main.py` is the whole engine: bitboard move generation for 8×8 English draughts (compulsory captures, multi-jumps, crowning ends the move), alpha-beta search with a transposition table and capture-only quiescence under a fixed node budget, and a material plus piece-square evaluation. It talks to the trial env over HTTP at `MAKEFUN_ENV_URL` and plays every game of the gauntlet until the trial ends. The committed `main.py` is the official `makefun compress` pack of the readable source (kept beside the sessions at submission time); the source itself is the engine, the pack only fits it in the 4 KB cap.

Run it with the trial env up:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 MAKEFUN_TRIAL_SEED=1 python3 main.py
```

Practice trials so far: Elo 915 / 1060 / 1035 / 1067 / 1087 / 1094 / 1113 / 1027 / 988 across nine local trials (mean ≈ 1043) against the house ladder, above the 822.6 house-baseline bar. The shipped version (fixed 20,000-node budget) scored 1060 / 1035 / 1027 / 988 on its trials, using about 220 of the 360 seconds of trial clock.
