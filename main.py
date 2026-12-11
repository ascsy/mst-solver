#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz solver (make.fun).

Reads one graph from stdin: first line N M, then M lines "u v w"
(0-based endpoints, integer weight, may be negative). Prints the exact
total weight of the minimum spanning tree, or -1 if disconnected.
N == 1 prints 0.

Algorithm: Kruskal with union-find (path halving + union by size).
Edges are sorted by weight with the C-level Timsort; the union-find
loop is the only Python-level per-edge work and exits as soon as
N-1 edges are taken. Standard library only, no network.
"""
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    if n <= 1:
        sys.stdout.write("0")
        return
    # Triples (u, v, w) start at index 2; build (w, u, v) tuples so
    # the sort key is the weight.
    edges = list(zip(data[4::3], data[2::3], data[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    used = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            used += 1
            if used == need:
                break
    sys.stdout.write(str(total) if used == need else "-1")


if __name__ == "__main__":
    main()
