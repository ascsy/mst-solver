#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz solver (make.fun).

Reads one graph from stdin: first line N M, then M lines "u v w"
(0-based endpoints, integer weight, may be negative). Prints the exact
total weight of the minimum spanning tree, or -1 if disconnected.
N == 1 prints 0.

Algorithm: Kruskal with union-find (path halving + union by size).
Edges are sorted by weight only (operator.itemgetter(0)): comparing
plain ints is about twice as fast as comparing (w, u, v) tuples, and
ties need no order since every MST has the same total weight. Two
inputs skip the sort entirely: fewer than n-1 edges can never connect
the graph, and exactly n-1 edges are the tree itself when connected,
so the union-find pass alone decides both. The union-find loop is the
only Python-level per-edge work and exits as soon as N-1 edges are
taken. Standard library only, no network.
"""
import sys
from operator import itemgetter


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    if n <= 1:
        sys.stdout.write("0")
        return
    m = data[1] if len(data) > 1 else 0
    if m < n - 1:
        # A connected graph on n vertices needs at least n-1 edges.
        sys.stdout.write("-1")
        return
    # Triples (u, v, w) start at index 2; build (w, u, v) tuples so
    # the sort key is the weight.
    edges = list(zip(data[4::3], data[2::3], data[3::3]))
    if m > n - 1:
        # With exactly n-1 edges the graph is its own spanning tree
        # when connected, so no sort is needed; the union-find pass
        # below decides it.
        edges.sort(key=itemgetter(0))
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
