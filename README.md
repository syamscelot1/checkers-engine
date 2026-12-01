# Tiny Checkers Engine — 4 KB of Python

[![checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/syamscelot1/checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/syamscelot1/checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A strong English-draughts (checkers) engine in a single `main.py`
(3,986 bytes), Python 3.13 standard library only, for the make.fun
bounty "The strongest checkers engine in 4 KB of Python".

## How it plays

- 64-bit bitboards, alpha-beta search with a transposition table
  (2^18 entries, exact/lower/upper flags, Zobrist-style hash key).
- Fixed-depth root search (7 plies) with a fixed node budget
  (5,500 nodes/move) — fully deterministic, never a clock.
- Capture extension: the search continues through forced captures.
- Move ordering: captures by pieces taken, then crowning.
- PVS (principal variation search) + LMR (late move reduction).
- Futility pruning at depth 1–2 on quiet positions.
- Evaluation: material (man 100, king 175) + piece-square tables
  (men advance, kings centralise). Single-reply extension.
- Talks to the env over HTTP (`POST /game`, `POST /move`); if a move
  is ever rejected it falls back to the first legal move.

## Results (local practice trials)

Trial-0 (fixed house seed): Elo ~960 (5W/15D/4L), no games lost on
time. Official `grade-local --instances 7` (process driver):
mean Elo 859.43 (90% CI 799.32–919.53), 4.43 W / 13.71 D / 5.86 L
per trial, 7/7 trials working, 0 timeouts, 0 nondeterministic
games. Move generation verified against the env on 600 random
positions (0 mismatches); evaluation verified against the reference
(0 mismatches); an L1 regrade reproduced the result byte for byte.

## Files

- `main.py` — the whole engine (3,986 bytes).
- `LICENSE` — MIT.

## Run it

Set `MAKEFUN_ENV_URL` to the env server and run `python3 main.py`.
It plays every game the env serves until the trial is done.
