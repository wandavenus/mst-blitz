# MST Blitz — fastest exact minimum spanning tree solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wandavenus/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wandavenus/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?ref=wndavenznchole).

`main.py` reads the graph from the single file in `/input` and writes the
exact total weight of a minimum spanning tree (or `-1` when the graph is
disconnected) to `/output/<id>.out`. Weights reach `2^62 - 1` and the
answer can pass `2^63`; everything stays in exact Python integers.

How it stays fast:

- **Parsing is the bottleneck**, so the input bytes are translated into a
  JSON array (spaces/newlines become commas) and decoded by the C scanner
  in `json.loads` — measurably faster than `map(int, data.split())` on
  19-digit weights.
- Edges live in three parallel lists sliced from the flat number list;
  sorting edge indices by weight via `ws.__getitem__` keeps comparisons
  in C and avoids per-edge tuples or packed big ints.
- Kruskal scan with iterative path halving and union by size, stopping
  the moment `n - 1` edges are taken (dense graphs finish early).

Verified on all 7 public examples (including the 17,600-vertex practice
test) and against a reference Kruskal on 300 random graphs with loops,
repeated edges, zero weights and near-`2^62` weights.
