[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/calonrajaofficial/maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/calonrajaofficial/maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# maze-blitz

Exact shortest-path solver for batches of grid mazes, built for speed: it reads
a batch from `/input/<id>.in` and writes one answer per maze to
`/output/<id>.out` — the fewest 4-directional steps from `S` to `E`, or `-1`
if unreachable. File-in/file-out only (standard input is closed and standard
output is unread when graded).

## How it wins on CPU time

Bidirectional breadth-first search, one layer at a time, alternating strictly
between the start side and the exit side, over a flat grid padded with walls:

- **No separate `seen` array.** The grid is a `bytearray`: `#` (35) is wall or
  padding, cells visited from `S` are marked 37, cells visited from `E` are
  marked 36. Open cells (`.`, `S`, `E`) are all above 37, so a single byte
  comparison tells open from wall-or-visited.
- **First meeting is the answer.** The two depths grow by exactly one per
  half-layer, so the first time the frontiers touch, `ds + de` is the shortest
  distance — the search returns immediately, without finishing the layer.
- **Either frontier running dry ends the search.** An unreachable exit needs
  no full exploration of the other side: whichever reachable component is
  smaller decides.
- Parsing is a single `data.split()`; `S`/`E` are found with C-level
  `bytes.find`; there are no per-cell Python loops anywhere in the hot paths.

Measured locally (VM, Python 3.12): the bidirectional solver beats the plain
flat-BFS version 1.44x on a 12-test synthetic suite modelled on the hidden
tests (124 ms vs 179 ms total). The plain version was kept as the reference
during development and also matches the oracle everywhere.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Local results

All 3 public examples match the reference exactly (p1-practice: 0.049–0.065 s
per subprocess run including interpreter start, cap 0.75 s). 500 random small
mazes plus 472 extra cases (large, serpentine, perfect/braided, pockets,
rooms, 64-maze batches) match an independent BFS oracle 972/972. Edge cases
verified: 2x2, 2x120, 120x2, S boxed in, E reachable only diagonally (-1),
unreachable, single 120x120, answers over 1,000 steps.
