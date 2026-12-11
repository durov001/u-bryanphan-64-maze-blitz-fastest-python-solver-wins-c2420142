[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/durov001/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/durov001/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-MAZE BLITZ — flat wall-padded BFS, least CPU time

An entry for the [make.fun competition "64-Maze Blitz: Fastest Python Solver Wins"](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) (u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

`main.py` (Python 3.13, standard library only) reads a batch of mazes from
`/input/<id>.in` and writes one shortest-path length per maze (or `-1`) to
`/output/<id>.out`. Each maze is laid out once as a flat `bytearray` padded
with walls, so BFS needs no bounds checks; visited cells are marked by
turning them into walls in the same array, and the search runs layer by
layer with unrolled 4-neighbour checks.
