# Tiny Checkers — a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kunala23/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kunala23/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of Python,
written for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)
competition "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: it talks to the trial env over HTTP
(`POST /game`, `POST /move`), plays up to 24 games against the house
ladder, and exits when the trial is done. No model calls, no other network.

How it plays:

- Full legal-move generation: compulsory captures, multi-jumps, kinging
  (a man reaching the far rank is crowned and the move ends there).
- Negamax alpha-beta search with a transposition table, TT move ordering,
  MVV-ordered captures, and quiescence through forced captures.
- Iterative deepening (depth 1–20) under a fixed 8,000-node budget per
  move — never a clock, so a replayed trial plays the same moves.
- Evaluation: material (man 100, king 175) plus piece-square terms for
  men (advancement, back-rank guard) and kings (centralisation).
- The 40-ply no-capture draw and the 400-ply cap are the env's to enforce;
  the search treats 40 plies without a capture as a draw.

## Grade it locally

From the competition kit directory:

    node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver docker

Local practice result (kit `grade-local`, process driver, practice
trials 0–1): Elo 1073 and 1057 (6 wins, 15 draws, 3 losses; 6 wins,
12 draws, 6 losses). Re-graded 2026-12-01 before submission (trial 0):
Elo 1011 (1 win, 17 draws, 6 losses), 109.2 s, 0 model calls, $0 —
in the same v3 family range; practice Elo varies with the fresh house
seed each run.

Revision after that re-grade: if the 8,000-node budget ever dies before
depth 1 completes, the engine now falls back to its own best-ordered
move instead of the env's first legal move (no behaviour change in
normal play — depth 1 never exhausts the budget).

## License

MIT — see `LICENSE`.
