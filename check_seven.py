"""Seven-vertex finite checks. Standard Python 3.10+, assertions enabled."""
from collections import Counter, defaultdict
from itertools import combinations, permutations
from math import comb, factorial, prod


def pairs(xs):
    return combinations(sorted(xs), 2)


V = tuple(range(7))
edges = list(pairs(V))
index = {e: j for j, e in enumerate(edges)}
subs = [(frozenset(W), [index[e] for e in pairs(W)])
        for a in (3, 4, 5, 6) for W in combinations(V, a)]
perm = [tuple(index[tuple(sorted((pi[x], pi[y])))] for x, y in edges)
        for pi in permutations(V)]


def shapes(total, max_run=4):
    if not total:
        yield ()
    for r in range(min(total, max_run), 0, -1):
        for tail in shapes(total - r, r):
            yield (1 + r,) + tail


def orbits(shape, free, group):
    """Represent ordered nontrivial color classes by successive stabilizers."""
    if not shape:
        yield (), len(group)
        return
    rest = set(combinations(sorted(free), shape[0]))
    while rest:
        item = rest.pop()
        stab = []
        for pi in group:
            q = tuple(sorted(pi[i] for i in item))
            rest.discard(q)
            if q == item:
                stab.append(pi)
        for tail, g in orbits(shape[1:], free.difference(item), stab):
            yield (item,) + tail, g


def check_orbit(parts):
    label = list(range(21))
    for part in parts:
        for pos in part:
            label[pos] = part[0]
    tight = {i: [] for i in (3, 4, 5, 6)}
    for W, E in subs:
        if len(W) == 6:
            continue  # at most four repetitions globally
        reps = len(E) - len({label[j] for j in E})
        if reps > len(W) - 2:
            return False
        if reps == len(W) - 2:
            tight[len(W)].append(W)
    active = {(x, label[i]) for i, e in enumerate(edges) for x in e}

    def gaps(W):
        P = [(e, label[index[e]]) for e in pairs(W)]
        return {(x, c) for x in W for _, c in P} - {(x, c) for e, c in P for x in e}

    missing = {T: next(iter(gaps(T))) for T in tight[3]}
    mult = Counter(missing.values())
    assert max(mult.values(), default=0) <= 2
    private_seen = set()
    for A in tight[4]:
        Ts = [T for T in tight[3] if T <= A]
        U = gaps(A)
        Q = U - {missing[T] for T in Ts}
        assert len(Ts) <= 3 and len(U & active) <= 2
        assert not Q & private_seen
        private_seen |= Q
        grow = any(A < W for W in tight[5])
        if grow:
            assert all(mult[q] <= 1 for q in Q)
        else:
            assert not U & active
        if len(Ts) >= 2:
            assert len(Q) >= 3
        for T in Ts:
            if missing[T] not in U:
                assert len(Ts) == 1 and len(Q) == 5
                assert sum(133 - 61 * mult[q] for q in Q - active) >= (61 if grow else 55)
        if len(Ts) >= 2:
            assert sum(133 - 61 * mult[q] for q in Q - active) >= 24
    return True


def exhaustive():
    tally = []
    for excess in range(5):
        all_count = sparse = tested = 0
        for shape in shapes(excess):
            normalizer = prod(factorial(j) for j in Counter(shape).values())
            total_shape = valid_shape = 0
            for parts, g in orbits(shape, set(range(21)), perm):
                weight = len(perm) // g
                total_shape += weight
                if check_orbit(parts):
                    valid_shape += weight
                tested += 1
            assert total_shape % normalizer == valid_shape % normalizer == 0
            expected = factorial(21) // factorial(21 - sum(shape)) // prod(factorial(d) for d in shape)
            assert total_shape == expected
            all_count += total_shape // normalizer
            sparse += valid_shape // normalizer
        tally.append(all_count)
        print(f"K7 repetitions {excess}: {all_count} patterns, {sparse} sparse, "
              f"{tested} ordered-class representatives")
    assert sum(tally) == 35995730


def core():
    F = {(0, 1): 0}
    for i in range(4):
        x = i // 2
        a, b = 2 + 2*i, 3 + 2*i
        F[a, b] = 0
        F[x, a] = F[x, b] = i + 1
    return F


def odd_orders():
    tests = 0
    for d in range(1, 151):
        p = 6 * d + 1
        s = d + 1
        assert min(3 * s - 2, 9 * s - p - 1) >= 3 * d
        for b in range(2 * d):
            a = max(0, 3 * d - b + 1)
            b0 = 2 * (b // 2)
            a0 = (6 * d - 3 * b0) // 2
            assert a0 <= a and 2 * a0 + 3 * b0 == p - 1
            tests += 1
    print(f"Odd orders 7 through 901 in the 1 mod 6 family: {tests} boundary tests")


def double_core():
    # Merge two cores along the unfilled pair {1,2}.
    F = core()
    def other(i):
        return i if i in (1, 2) else i + 10
    for (i, j), c in core().items():
        e = tuple(sorted([other(i), other(j)]))
        assert e not in F
        F[e] = c + 5
    V0 = sorted(set().union(*(set(e) for e in F)))

    def view(Y):
        return [(e, F[e]) for e in pairs(Y) if e in F]

    tight = defaultdict(list)
    for k in range(2, 8):
        for Y in combinations(V0, k):
            X = view(Y)
            r = len(X) - len({c for _, c in X})
            assert r <= min(k - 2, 4)
            if X and r == k - 2:
                tight[k].append(Y)
    holes = {e for Y in tight[4] for e in pairs(Y) if e not in F}
    assert len(holes) == 15 and len(tight[4]) == 8
    assert not any(e in holes for Y in tight[5] for e in pairs(Y))
    for c, e in enumerate(sorted(holes), 10):
        F[e] = c
    gaps = []
    cc = set()
    for Y in tight[4]:
        colors = {c for _, c in view(Y)}
        assert len(colors) == 4
        cc.update(pairs(colors))
        private = {(x, c) for x in Y for c in colors} - {(x, c) for e, c in view(Y) for x in e}
        assert len(private) == 5
        gaps.extend(sorted(private))
    assert len(gaps) == len(set(gaps)) == 40
    assert not set(gaps) & {(x, c) for e, c in F.items() for x in e}
    for k in (3, 5):
        assert all(not (({(x, c) for x in Y for _, c in view(Y)}) & set(gaps))
                   for Y in tight[k])
    print("Two cores:", [(k, len(v)) for k, v in sorted(tight.items())],
          "tight supports before filling, 15 distinct gaps, 40 missing incidences")

    # Direct maximization over old vertices and all complete new leaf pairs.
    # A lone new leaf contributes no repetition, so no violation is missed.
    base = list(gaps) * 2
    checks = 0
    tcounts = Counter()
    for k in range(8):
        for Y in combinations(V0, k):
            J = view(Y)
            used = {c for _, c in J}
            old = len(J) - len(used)
            for count in range((7 - k)//2 + 1):
                size = k + 2 * count
                if size < 2:
                    continue
                for selected in combinations(base, count):
                    added = sum(x in Y for x, _ in selected)
                    new = len({c for _, c in selected} - used)
                    r = old + added + count - new
                    assert r <= min(size - 2, 4)
                    if r == size - 2 and (size > 2 or count or J):
                        tcounts[size] += 1
                        if count and size > 2:
                            assert (k, size) in ((1, 3), (1, 5), (4, 6))
                    checks += 1
    for i, (x, c) in enumerate(base):
        a, b, label = 20 + 2*i, 21 + 2*i, 100 + i
        F[x, a] = F[x, b] = label
        F[a, b] = c
        cc.add((c, label))
    vc = {(x, c) for e, c in F.items() for x in e} | set(gaps)
    assert (len(F), len(vc), len(cc)) == (281, 514, 128)
    print(f"After 80 additions: {checks} old-set and complete-pair choices checked")
    print("  tight support counts excluding lone new leaves:", sorted(tcounts.items()))
    print(f"  edges {len(F)}, vertex-color pairs {len(vc)}, color pairs {len(cc)}")


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    exhaustive()
    double_core()
    odd_orders()

