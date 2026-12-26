"""Finite checks for the paper. Python 3.10+, standard library, assertions enabled."""
from collections import Counter
from itertools import combinations
from math import comb, isqrt
import random


def pairs(xs):
    return combinations(xs, 2)


def partitions(m, budget):
    # Canonical (restricted growth) labelings of m positions with given defect bound.
    a = [0] * m

    def extend(i, k, left):
        if left == 0:
            yield tuple(a[:i]) + tuple(range(k, k + m - i))
        elif i == m:
            yield tuple(a)
        else:
            for j in range(k + 1):
                a[i] = j
                yield from extend(i + 1, max(j + 1, k), left - (j < k))

    yield from extend(0, 0, budget)


def record(F, vs):
    """Number of repetitions and missing incidences on an induced graph."""
    edges = [e for e in pairs(sorted(vs)) if e in F]
    colors = set().union(*(F[e] for e in edges))
    used = {(x, c) for e in edges for x in e for c in F[e]}
    return (sum(len(F[e]) for e in edges) - len(colors),
            {(x, c) for x in vs for c in colors} - used)


def adjacent(s):
    # All ways to label K4 by s-sets with at most two repetitions.
    vertices = list(range(4))
    edges = list(pairs(vertices))
    valid = candidates = count = 0
    for labels in partitions(6 * s, 2):
        count += 1
        F = {e: set(labels[i * s:(i + 1) * s]) for i, e in enumerate(edges)}
        if any(len(row) != s for row in F.values()):
            continue
        tests = [record(F, vs) for vs in combinations(vertices, 3)]
        if max(r for r, _ in tests) > 1:
            continue
        valid += 1
        miss = [m for r, m in tests if r == 1]
        for a, b in pairs(miss):
            candidates += 1
            assert len(a) == len(b) == 3 * s - 2
            assert not a & b
            assert a | b <= record(F, vertices)[1]
    print(f"K4 width {s}: {count} patterns, {valid} sparse, "
          f"{candidates} adjacent repeated triangle pairs")


def six():
    vertices = list(range(6))
    edges = list(pairs(vertices))
    idx = {e: i for i, e in enumerate(edges)}
    tests = [(tuple(idx[e] for e in pairs(vs)), a - 2)
             for a in range(3, 6) for vs in combinations(vertices, a)]
    chosen = [[idx[tuple(sorted([x, y]))] for y in vertices if y != x] for x in vertices]
    count = valid = 0
    freq = Counter()
    for labels in partitions(15, 3):
        count += 1
        if any(len(I) - len({labels[i] for i in I}) > bound for I, bound in tests):
            continue
        valid += 1
        active = {(x, labels[i]) for i, e in enumerate(edges) for x in e}
        unused = 6 * len(set(labels)) - len(active)
        T = []
        for incident in chosen:
            first = {}
            for i in incident:
                c = labels[i]
                if c in first:
                    v = set(edges[i] + edges[first[c]])
                    T.append(frozenset(idx[e] for e in pairs(sorted(v))))
                else:
                    first[c] = i
        n = len(T)
        assert len(set(T)) == n == 30 - len(active)
        blocks = []
        for t in T:
            hit = [b for b in blocks if b[0] & t]
            blocks = [b for b in blocks if not b[0] & t]
            blocks.append((t.union(*(b[0] for b in hit)), 1 + sum(b[1] for b in hit)))
        z = sum(j > 1 for _, j in blocks)
        assert all(1 <= j <= 3 and len(B) == 2 * j + 1 for B, j in blocks)
        assert z <= unused and 3 * n <= 15 + 2 * z
        freq[tuple(sorted(j for _, j in blocks))] += 1
    print(f"K6 width 1: {count} threshold patterns, {valid} sparse")
    print("  sparse patterns by selected component sizes:", sorted(freq.items()))


def inspect(F, s):
    vertices = sorted(set().union(*(set(e) for e in F)))
    active = {(x, c) for e in F for x in e for c in F[e]}
    assert all(len(row) == s for row in F.values())
    nonedges = set()
    misses = {2: set(), 3: set(), 5: set()}
    tight = Counter()
    for k in range(2, 7):
        for vs in combinations(vertices, k):
            r, missing = record(F, vs)
            assert r <= k - 2 and (r < k - 2 or k < 6)
            if r == k - 2 and (k > 2 or vs in F):
                tight[k] += 1
                assert k in (2, 3, 5)
                holes = {e for e in pairs(vs) if e not in F}
                assert not holes or k == 5
                nonedges |= holes
                misses[k] |= missing - active
    return nonedges, misses, sorted(tight.items())


def glue(F, vertices, colors):
    # Merge two disjoint copies along the specified symbols.
    V = set().union(*(set(e) for e in F))
    C = set().union(*F.values())
    dv, dc = 1 + max(V), 1 + max(C)
    moved = {tuple(sorted(x if x in vertices else x + dv for x in e)):
             {c if c in colors else c + dc for c in label}
             for e, label in F.items()}
    assert not F.keys() & moved.keys()
    return F | moved


def amplification_example(s):
    F = {(0, 1): set(range(s)),
         (0, 2): {0} | set(range(s, 2 * s - 1)),
         (1, 2): set(range(2 * s - 1, 3 * s - 1))}
    assert (0, 2 * s - 1) in inspect(F, s)[1][3]
    F1 = glue(F, {0}, {2 * s - 1})
    holes, _, sig1 = inspect(F1, s)
    assert len(holes) == 4
    F2 = glue(F1, set(min(holes)), set())
    holes, _, _ = inspect(F2, s)
    assert len(holes) == 7
    start = max(set().union(*F2.values())) + 1
    for e in sorted(holes):
        F2[e] = set(range(start, start + s))
        start += s
    holes, misses, sig2 = inspect(F2, s)
    assert not holes
    v, c = min(misses[5] - misses[3])
    F3 = glue(F2, {v}, {c})
    holes, _, sig3 = inspect(F3, s)
    assert not holes
    print(f"Three joins, width {s}: tight vertex sets by size {sig1} -> {sig2} -> {sig3}")


def palette_example():
    # Explicit instance of the finite-field palette construction.
    s, a, r = 3, 8, 11
    blocks = [{i * r + ((i + 1) * u + v) % r for i in range(a)}
              for u in range(r) for v in range(r)]
    rand = random.Random(20261227)
    owner = {}
    triangles = []
    open_pairs = set()
    for i, block in enumerate(blocks):
        p = sorted(block)
        rand.shuffle(p)
        labels = [set(p[:3]), {p[0], p[3], p[4]}, set(p[5:])]
        triangles.append(labels)
        for q in pairs(sorted(block)):
            assert q not in owner
            owner[q] = i
            if not any(set(q) <= label for label in labels):
                open_pairs.add(q)
    h = comb(a, 2)
    assert len(owner) == h * r * r
    assert len(open_pairs) == (h - 3 * comb(s, 2)) * r * r
    # rho = (h+s+sqrt(h^2+2hs))/(2s^2) - 3
    # Derivation by rationalizing 1/beta and squaring.
    N = r * r
    A = h * h + 2 * h * s
    target = ((h + s) * N + isqrt(A * N * N)) // (2 * s * s) - 3 * N
    extras = []
    for W in combinations(range(a * r), s):
        Q = set(pairs(W))
        if Q <= open_pairs and len({owner[q] for q in Q}) == len(Q):
            extras.append(set(W))
            open_pairs -= Q
            if len(extras) == target:
                break
    assert len(extras) == target > 0
    # Direct enumeration of fragments by component. At most 3 components fit.
    comps = triangles + [[A] for A in extras]
    opts = []
    for part in comps:
        cur = []
        for k in range(1, len(part) + 1):
            for sub in combinations(part, k):
                palette = set().union(*sub)
                cur.append((2 if k == 1 else 3, k, palette))
        opts.append(cur)
    counts = Counter()
    for U, V in pairs(opts):
        for x, k1, a1 in U:
            for y, k2, a2 in V:
                R = s * (k1 + k2) - len(a1 | a2)
                assert R <= {4: 1, 5: 3, 6: 3}[x + y]
                counts[x + y, R] += 1
    # All triples of graph edges. Bit masks count repetitions directly.
    masks = [sum(1 << c for c in label) for part in comps for label in part]
    triple = Counter(3 * s - (x | y | z).bit_count() for x, y, z in combinations(masks, 3))
    assert max(triple) <= 3
    print(f"Affine palette over F_{r}: {N} triangles and {target} single edges")
    print("  two components by (vertices, repetitions):", sorted(counts.items()))
    print("  three graph edges by repetitions:", sorted(triple.items()))


def branches():
    for s in range(1, 10001):
        h = comb(3 * s - 1, 2)
        P = (6 * s - 1) ** 2 - 12 * h
        assert P == -18 * s * s + 42 * s - 11
        assert (P > 0) == (s <= 2)
        if s >= 3:
            A = h * h + 2 * h * s
            assert isqrt(A) == h + s - 1
            assert 8 * h < (6 * s - 1) ** 2
            assert h - 3 * comb(s, 2) > 6 * comb(s, 2)
    print("Branch, non-square and capacity tests for widths 1 through 10000 passed")


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    for width in range(1, 5):
        adjacent(width)
    six()
    for width in range(1, 4):
        amplification_example(width)
    palette_example()
    branches()

