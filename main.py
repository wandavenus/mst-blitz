"""Minimum Spanning Tree Blitz solver.

Reads the single graph file in the input directory and writes the exact
total weight of a minimum spanning tree (or -1 when disconnected) to the
matching .out file in the output directory.

Speed notes (the contest ranks by CPU time):
- Parsing dominates, so the input bytes are turned into a JSON array
  (spaces and newlines become commas) and decoded by the C scanner in
  json.loads, which converts the up-to-19-digit weights far faster
  than map(int, data.split()). The format guarantees plain decimal
  numbers separated by single spaces with LF line ends, so the
  translation is exact.
- Edges stay in three parallel lists (us, vs, ws) sliced out of the
  flat number list; sorting edge indices by weight through
  ws.__getitem__ keeps comparisons in C and avoids building tuples
  or packed big ints per edge.
- Kruskal scan with iterative path halving and union by size (the
  size rule keeps the rising-weight chain test shallow), stopping
  as soon as n - 1 edges are taken.
"""

import json
import os

_TO_COMMA = bytes.maketrans(b"\n ", b",,")


def solve(data):
    nums = json.loads(b"[" + data.strip().translate(_TO_COMMA) + b"]")
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    order = sorted(range(m), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        ru = us[i]
        rv = vs[i]
        if ru == rv:  # a loop never joins a spanning tree
            continue
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans) + "\n")


main()
