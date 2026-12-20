#!/usr/bin/env python3
"""Fastest shortest-path solver for one or more ASCII mazes.

Input format: one or more grids separated by exactly one blank line.
Each grid uses '#' for walls, '.' for open cells, and exactly one 'S'
(start) and one 'E' (exit). For every grid the program prints the
length, in 4-directional steps, of the shortest S-to-E path, or -1
when the exit is unreachable.

In the judge environment the sole ``/input/<id>.in`` file is read and
the answer is written to ``/output/<id>.out``. When ``/input`` does
not exist, stdin/stdout are used instead, which keeps local testing
simple.

Speed notes:
- the whole input is read as bytes in one call;
- each grid is padded with a wall border, so neighbour offsets
  (-1, +1, -width, +width) can never wrap around a row edge and the
  inner loop needs no column/bounds checks at all;
- walls are turned into a ``visited`` bytearray with a C-level
  ``bytes.translate`` pass;
- breadth-first search expands one whole level at a time using plain
  Python lists as frontiers, so no per-cell distance array and no
  deque overhead are needed: the level number is the distance.
"""

import os
import sys

# Translation table: '#' (35) -> 1 (blocked/visited), everything else -> 0.
_WALL_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def solve_maze(block):
    """Return the shortest S-to-E distance for one maze block (bytes)."""
    rows = block.split(b"\n")
    width = len(rows[0]) + 2  # +2 for the left/right wall border
    border = b"#" * width
    padded = b"".join(
        [border] + [b"#" + row + b"#" for row in rows] + [border]
    )

    start = padded.find(b"S")
    goal = padded.find(b"E")
    visited = bytearray(padded.translate(_WALL_TABLE))
    visited[start] = 1

    frontier = [start]
    distance = 0
    while frontier:
        distance += 1
        nxt = []
        append = nxt.append
        for idx in frontier:
            neighbour = idx - 1
            if not visited[neighbour]:
                visited[neighbour] = 1
                append(neighbour)
            neighbour = idx + 1
            if not visited[neighbour]:
                visited[neighbour] = 1
                append(neighbour)
            neighbour = idx - width
            if not visited[neighbour]:
                visited[neighbour] = 1
                append(neighbour)
            neighbour = idx + width
            if not visited[neighbour]:
                visited[neighbour] = 1
                append(neighbour)
        # One C-level scan of the finished level replaces a Python-level
        # goal comparison for every neighbour of every cell. The goal is
        # an ordinary open cell here, so it lands in ``nxt`` exactly when
        # the shortest path reaches it; this also covers degenerate
        # one-row / one-column mazes (e.g. "SE" -> 1) with no special case.
        if goal in nxt:
            return distance
        frontier = nxt
    return -1


def solve(data):
    """Solve every maze in ``data`` (bytes) and return the output bytes."""
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    data = data.strip(b"\n")
    if not data:
        return b""
    answers = [str(solve_maze(block)) for block in data.split(b"\n\n")]
    return ("\n".join(answers) + "\n").encode()


def main():
    input_dir = "/input"
    if os.path.isdir(input_dir):
        names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(input_dir, name), "rb") as handle:
                data = handle.read()
            os.makedirs("/output", exist_ok=True)
            out_path = os.path.join("/output", name[:-3] + ".out")
            with open(out_path, "wb") as handle:
                handle.write(solve(data))
            return
    sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
