"""Verify a counterexample to AutoGraphForge entry 338c86c3.

Entry: for nontrivial cubic graphs, triameter(G) <= (5/2)*H(G) - 3/2,
where H is the harmonic index.  In a cubic graph H = n/2, so the bound
is (5n - 6)/4.

Python 3.10+, standard library only.  The census step needs nauty's `geng`
on PATH (brew install nauty / apt install nauty); it is skipped otherwise.
"""
import itertools
import shutil
import subprocess
from collections import deque
from fractions import Fraction


def distances(n, adj):
    table = []
    for s in range(n):
        d = [-1] * n
        d[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for w in adj[v]:
                if d[w] < 0:
                    d[w] = d[v] + 1
                    q.append(w)
        table.append(d)
    return table


def adjacency(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    return adj


def triameter(n, adj):
    d = distances(n, adj)
    assert all(x >= 0 for row in d for x in row), "graph must be connected"
    best, arg = 0, None
    for a, b, c in itertools.combinations(range(n), 3):
        t = d[a][b] + d[b][c] + d[a][c]
        if t > best:
            best, arg = t, (a, b, c)
    return best, arg


def harmonic_index(n, adj):
    return sum(Fraction(2, len(adj[a]) + len(adj[b]))
               for a in range(n) for b in adj[a] if a < b)


def bound(h):
    return Fraction(5, 2) * h - Fraction(3, 2)


class Builder:
    def __init__(self):
        self.n = 0
        self.edges = []

    def new(self, count):
        ids = list(range(self.n, self.n + count))
        self.n += count
        return ids

    def edge(self, a, b):
        self.edges.append((a, b))

    def k4_subdivided(self):
        """K4 with one edge subdivided; returns the subdivision vertex."""
        a = self.new(5)
        for u, v in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 4), (4, 1)]:
            self.edge(a[u], a[v])
        return a[4]

    def k4_minus_edge(self):
        m = self.new(4)
        for u, v in [(0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]:
            self.edge(m[u], m[v])
        return m[0], m[1]

    def cube_subdivided(self):
        """3-cube with one edge subdivided; returns the subdivision vertex."""
        c = self.new(8)
        for x in range(8):
            for bit in (1, 2, 4):
                y = x ^ bit
                if x < y and (x, y) != (0, 1):
                    self.edge(c[x], c[y])
        s = self.new(1)[0]
        self.edge(c[0], s)
        self.edge(s, c[1])
        return s

    def k33_minus_edge(self):
        k = self.new(6)
        for i in range(3):
            for j in range(3, 6):
                if (i, j) != (0, 3):
                    self.edge(k[i], k[j])
        return k[0], k[3]


def chain(end_block, middle_block, k):
    b = Builder()
    left = end_block(b)
    prev = left
    for _ in range(k):
        x, y = middle_block(b)
        b.edge(prev, x)
        prev = y
    right = end_block(b)
    b.edge(prev, right)
    return b.n, b.edges


def check_graph(label, n, edges, expect_cubic=True):
    adj = adjacency(n, edges)
    if expect_cubic:
        assert all(len(x) == 3 for x in adj), f"{label}: not cubic"
    t, arg = triameter(n, adj)
    bd = bound(harmonic_index(n, adj))
    print(f"{label}: n={n} triameter={t} bound={bd} "
          f"violates={t > bd} excess={t - bd} witness={arg}")
    return t, bd


def census(max_n=14):
    geng = shutil.which("geng") or shutil.which("nauty-geng")
    if not geng:
        print("census skipped: geng not found")
        return
    total = 0
    for n in range(4, max_n + 1, 2):
        out = subprocess.run([geng, "-c", "-d3", "-D3", "-q", str(n)],
                             capture_output=True, text=True, check=True).stdout.split()
        bad = []
        for g6 in out:
            edges = graph6_edges(g6)
            adj = adjacency(n, edges)
            t, _ = triameter(n, adj)
            if t > bound(harmonic_index(n, adj)):
                bad.append(g6)
        total += len(out)
        print(f"census n={n}: {len(out)} connected cubic graphs, "
              f"{len(bad)} violate the bound {bad}")
    print(f"census total connected cubic graphs, n<={max_n}: {total}")


def graph6_edges(s):
    b = [ord(c) - 63 for c in s]
    n = b[0]
    bits = []
    for x in b[1:]:
        bits += [(x >> i) & 1 for i in range(5, -1, -1)]
    edges, k = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                edges.append((i, j))
            k += 1
    return edges


def main():
    print("== 14-vertex counterexample (one middle block)")
    n, e = chain(Builder.k4_subdivided, Builder.k4_minus_edge, 1)
    t, bd = check_graph("k=1", n, e)
    assert (n, t, bd) == (14, 17, 16)

    print("== K4 chain family, 4k+10 vertices; claim tr = 6k+11, excess k")
    for k in range(1, 7):
        n, e = chain(Builder.k4_subdivided, Builder.k4_minus_edge, k)
        t, bd = check_graph(f"k={k}", n, e)
        assert n == 4 * k + 10 and t == 6 * k + 11 and t - bd == k

    print("== planar triangle-free family; claim n=6k+18, tr=8k+15")
    for k in (1, 2, 3, 12, 13, 14):
        n, e = chain(Builder.cube_subdivided, Builder.k33_minus_edge, k)
        t, bd = check_graph(f"k={k}", n, e)
        print(f"   claimed n={6*k+18}, claimed tr={8*k+15}, "
              f"claimed excess={Fraction(k,2)-6}")

    print("== census")
    census(14)


if __name__ == "__main__":
    main()
