# Fastest Python 3.13 Maze Shortest-Path Solver

Entry for the make.fun bounty "Fastest Python 3.13 Maze Shortest-Path Solver":
for every maze in a test file, write the number of moves in a shortest path
from S to E, or -1 if E cannot be reached.

`main.py` (Python 3.13, standard library only) reads the mazes from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one answer line per
maze to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`).

Approach: bidirectional breadth-first search, one whole level at a time,
always expanding the smaller frontier, over a byte grid padded with a row of
newlines above and below. The LF at each row end acts as a wall, so moves
never wrap and no bounds checks are needed. Visited marks (1 from S, 2 from
E) live in the grid itself; the first contact between the two visited balls
realises a shortest path. The four neighbour checks are unrolled.

Verified: all three public examples byte-identical; 3,000 random small mazes
checked against a naive BFS with no mismatches; synthetic 320k-cell mazes
(open, lattice, serpentine, perfect, no-path) each solve in roughly
0.05-0.14 s locally.

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/musefireflyy/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/musefireflyy/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
