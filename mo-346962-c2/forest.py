"""Finite checks for the graph observation in README.md (Python 3.10+).

Each labeled simple graph on 0 to 5 vertices is enumerated once. On forests we
verify diagonal scaling for two sample weightings. On every other graph we
construct one matrix with a nontrivial Jordan chain. The written proof
addresses arbitrary sizes and weights.
"""
from fractions import Fraction as Q
from itertools import combinations


def check(ok, *context):
    if not ok:
        raise AssertionError(context)


def graphs(n):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        yield {(i, j) for k, (i, j) in enumerate(pairs) if mask >> k & 1}


def components(adj):
    """Return components with the search tree directed from parent to child."""
    unseen = set(range(len(adj)))
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        vertices, tree = [root], []
        for i in vertices:
            for j in sorted(adj[i] & unseen):
                unseen.remove(j)
                vertices.append(j)
                tree.append((i, j))
        yield root, set(vertices), tree


def check_forest(n, edges, trees):
    for mixed in (False, True):
        def weight(i, j):
            sign = -1 if mixed and (i + j) % 2 else 1
            return sign * Q(2*i + j + 1, i + 1 if mixed else 1)

        # Store a_i = p_i^2 so even irrational scales need no approximation.
        a = {}
        for root, _, tree in trees:
            a[root] = Q(1)
            for i, j in tree:
                a[j] = a[i] * weight(j, i) / weight(i, j)
        check(len(a) == n and all(x > 0 for x in a.values()), n, edges, a)
        for i, j in edges:
            # These identities are exactly symmetry of P^{-1}TP for P=diag(p).
            check(weight(i, j) * weight(j, i) > 0, n, edges, i, j)
            check(a[j] * weight(i, j) == a[i] * weight(j, i), n, edges, i, j)


def find_cycle(adj, component):
    # Remove leaves. A cyclic component retains a nonempty subgraph with
    # minimum degree at least two, allowing a walk without immediate reversal.
    core = set(component)
    while True:
        leaves = {i for i in core if len(adj[i] & core) < 2}
        if not leaves:
            break
        core -= leaves
    check(core, "missing cycle", component)
    path = [min(core)]
    while True:
        j = min((adj[path[-1]] & core) - set(path[-2:]))
        if j in path:
            return path[path.index(j):]
        path.append(j)


def check_nonforest(n, edges, adj, component):
    cycle = find_cycle(adj, component)
    arcs = set(zip(cycle, cycle[1:] + cycle[:1]))
    reached = set(cycle)
    while reached != component:
        # Each newly reached vertex points towards the cycle.
        layer = {(i, min(adj[i] & reached)) for i in component - reached
                 if adj[i] & reached}
        check(layer, "disconnected component", n, edges)
        arcs.update(layer)
        reached.update(i for i, j in layer)
    for i, j in edges:
        if i in component and (j, i) not in arcs:
            arcs.add((i, j))

    # Symmetric unit weights elsewhere. Inside the chosen component use
    # labels w_i = i and set the diagonal to make each row sum zero.
    T = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        if i not in component:
            for j in adj[i]:
                T[i][j] = Q(1)
            continue
        outdeg = sum((i, j) in arcs for j in adj[i])
        indeg = sum((j, i) in arcs for j in adj[i])
        check(outdeg > 0 and outdeg + indeg == len(adj[i]), n, edges, i)
        k = Q(1 + indeg, outdeg)
        for j in adj[i]:
            T[i][j] = (k * int((i, j) in arcs) - int((j, i) in arcs)) / (j - i)
        T[i][i] = -sum(T[i])

    for i, j in combinations(range(n), 2):
        if (i, j) in edges:
            check(T[i][j] * T[j][i] > 0, "edge", n, edges, i, j)
        else:
            check(T[i][j] == T[j][i] == 0, "nonedge", n, edges, i, j)
    u = [int(i in component) for i in range(n)]
    w = [i * u[i] for i in range(n)]

    def apply(x):
        return [sum(a*b for a, b in zip(row, x)) for row in T]

    check(any(u) and apply(u) == [0] * n and apply(w) == u, "chain", n, edges)


def main():
    totals = [0, 0]
    for n in range(6):
        forests = cyclic = 0
        for edges in graphs(n):
            adj = [set() for _ in range(n)]
            for i, j in edges:
                adj[i].add(j)
                adj[j].add(i)
            trees = list(components(adj))
            # A connected simple graph contains a cycle iff |E| >= |V|.
            bad = next((v for _, v, _ in trees
                        if sum(len(adj[i]) for i in v) >= 2 * len(v)), None)
            if bad is None:
                check_forest(n, edges, trees)
                forests += 1
            else:
                check_nonforest(n, edges, adj, bad)
                cyclic += 1
        check(forests + cyclic == 2 ** (n * (n - 1) // 2), "total", n)
        totals[0] += forests
        totals[1] += cyclic
        print(f"n={n}  forests={forests:3}  nonforests={cyclic:3}  PASS")
    check(totals == [340, 760], "totals", totals)
    print(f"PASS  {totals[0]} forests, two sample weightings per forest")
    print(f"PASS  {totals[1]} nonforests, one Jordan chain construction per graph")
    print("Exact finite checks only. See README.md for the general argument.")


if __name__ == "__main__":
    main()
