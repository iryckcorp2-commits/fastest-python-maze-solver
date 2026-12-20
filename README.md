# fastest-python-maze-solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/iryckcorp2-commits/fastest-python-maze-solver/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/iryckcorp2-commits/fastest-python-maze-solver/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the make.fun bounty
[Fastest Python 3.13 maze shortest path](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447).

## Problem

The input file contains one or more maze grids separated by exactly one
blank line. Each grid is made of `#` (wall), `.` (open), exactly one `S`
(start) and exactly one `E` (exit). For every maze the solver prints one
line: the number of 4-directional steps on the shortest path from `S` to
`E`, or `-1` when the exit cannot be reached. Mazes can be up to
2000x2000, so the solver is built for speed under a tight time cap.

## How it works

`main.py` (Python 3.13, standard library only) reads the sole
`/input/<id>.in` file as bytes in one call and writes the answers to
`/output/<id>.out`; without `/input` it falls back to stdin/stdout for
local testing. Each grid is padded with a wall border, which removes all
row-wrap and bounds checks from the inner loop: neighbours are simply
`idx - 1`, `idx + 1`, `idx - width` and `idx + width` in the flattened
grid. A C-level `bytes.translate` pass turns walls into a `visited`
bytearray, and breadth-first search expands one whole level at a time
with plain lists as frontiers, so the level number is the distance and
no per-cell distance array or deque is needed. Reaching the exit is
detected with one C-level scan of each finished level.

## Usage

```sh
printf 'S..\n##.\n..E\n' | python3 main.py
# 4
```

## License

MIT, see [LICENSE](LICENSE).
