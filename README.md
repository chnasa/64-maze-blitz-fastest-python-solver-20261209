# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/chnasa/64-maze-blitz-fastest-python-solver-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/chnasa/64-maze-blitz-fastest-python-solver-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batches of grid mazes in one Python file
(stdlib `os` + `sys` only, no network, fully deterministic). For each maze
it returns the fewest 4-directional steps from `S` to `E`, or `-1` when `E`
cannot be reached.

## Run it

```sh
python3 main.py < sample.txt
# 8
# -1
```

Grading mode: the program reads the batch from `/input/<id>.in` (the only
file in `/input`) and writes one answer per maze to `/output/<id>.out`.
With no `.in` file in `/input` it reads stdin and writes stdout instead,
so the sample check in the bounty description works as written.

Input: line 1 is `T` (1..64); each maze starts with `R C` (2..120),
followed by `R` lines of `C` characters (`.`, `#`, `S`, `E`). Output: one
line per maze, the shortest step count or `-1`.

## Method

Bidirectional breadth-first search over a flat grid padded with walls,
chosen by a timed tournament of 11 variants on the public practice test
plus 15 synthetic suites (random walls, dense walls, rooms, open grids,
pocket traps, serpentine/spiral corridors, perfect/braided mazes, edge
shapes, a 250k-cell stress batch):

- **Parse (C-level):** the whole input is read once as bytes and split;
  each maze is rebuilt as one padded byte string (`#` borders), so the
  search never checks grid bounds.
- **Walls pre-marked:** the wall map is translated to a byte array and
  copied straight into two distance lists (`list(vis)`), so the inner
  loop needs no wall test at all — one `ds[n] == 0` check per neighbour.
- **Two-sided search:** frontiers expand from `S` and `E` together,
  always expanding the smaller one, and stop the moment they meet.
  This is what wins the unreachable-pocket tests: when one side is
  sealed in a small pocket, the search ends as soon as that pocket is
  exhausted instead of flooding the whole open grid.
- **Minimal startup:** only `os` and `sys` are imported; nothing runs
  at import time.

## Verified numbers

- **1200/1200 exact** on a seeded differential test (seed 20261216)
  against an independent naive `(row, col)` BFS reference, across 10
  regimes (tiny/small/medium, dense walls, open/cave, serpentine/spiral,
  rooms, perfect/braided, pocket traps, edge shapes).
- **All 3 public examples byte-identical** to the kit reference outputs
  (`ex1-brief`, `ex2-edges`, `p1-practice`), in both stdin mode and
  file mode (`/input/<id>.in` → `/output/<id>.out`), 2 runs each.
- **Practice test wall time 0.043 s** (local, whole process including
  Python startup; cap is 0.75 s) — the tournament champion's solve
  time on the practice test is 0.0136 s CPU (trimmed mean of 5 runs,
  net of null-entry control), about half the runner-up variant's.
- **Tournament:** 11 variants, 16 test files, pairwise Copeland
  +118 (139 wins / 21 losses); the bidirectional `list(vis)` variant
  totals 0.144 s CPU across the whole suite vs 0.221 s for the best
  one-sided BFS.
