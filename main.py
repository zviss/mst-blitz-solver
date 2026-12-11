"""Minimum Spanning Tree Blitz - make.fun entry.

Kruskal over edges sorted by weight, with an iterative union-find
(path halving + union by size). Reads the single /input/<id>.in
file and writes the MST total weight, or -1 when disconnected,
to /output/<id>.out.
"""

import os
import sys


def solve(data: bytes) -> int:
    """Return the MST weight of the graph in `data`, or -1."""
    nums = iter(map(int, data.split()))
    n = next(nums, 0)
    m = next(nums, 0)
    if n <= 1:
        return 0
    # Edges as (weight, u, v) so a plain sort orders by weight.
    edges = [(w, u, v) for u, v, w in zip(nums, nums, nums) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n

    def find(x: int) -> int:
        # Path halving: point every node at its grandparent.
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main() -> None:
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        answer = solve(fh.read())
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w", encoding="utf-8") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    sys.setrecursionlimit(1000000)
    main()
