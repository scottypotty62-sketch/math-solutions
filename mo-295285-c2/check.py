"""Check the factorization formula on every cycle type for 0 <= n <= 7.

Run with Python 3.8+ and the standard library. Permutations are tuples of
zero-based images. In the product a b, apply b first.
"""
from itertools import permutations
from math import factorial, prod


# Marcel's table, https://mathoverflow.net/questions/295285 (columns k=1,...,5).
MO_TABLE = {
    (1, 1, 1, 1, 1): (24, 50, 35, 10, 1),
    (2, 1, 1, 1): (48, 52, 18, 2, 0),
    (2, 2, 1): (80, 36, 4, 0, 0),
    (3, 1, 1): (72, 42, 6, 0, 0),
    (3, 2): (108, 12, 0, 0, 0),
    (4, 1): (96, 24, 0, 0, 0),
    (5,): (120, 0, 0, 0, 0),
}


def cycle_types(n, limit):
    """Partitions of n into weakly decreasing positive lengths."""
    if n == 0:
        yield ()
    for first in range(1, min(n, limit) + 1):
        for tail in cycle_types(n - first, first):
            yield (first,) + tail


def set_partitions(m):
    """Insert label m-1 into one existing block or a fresh singleton."""
    if m == 0:
        yield ()
        return
    label = m - 1
    for blocks in set_partitions(label):
        yield blocks + ((label,),)
        for j, block in enumerate(blocks):
            yield blocks[:j] + (block + (label,),) + blocks[j + 1:]


def formula(lengths):
    """Sum block factorials times z(z-1)...(z-q+1), lowest coefficient first."""
    counts = [0] * (sum(lengths) + 1)
    for blocks in set_partitions(len(lengths)):
        weight = prod(factorial(sum(lengths[i] for i in block)) for block in blocks)
        coeff = [weight]
        for j in range(len(blocks)):
            coeff = [u - j * v for u, v in zip([0] + coeff, coeff + [0])]
        for k, value in enumerate(coeff):
            counts[k] += value
    return tuple(counts)


def orbit_count(a, b):
    """Forward orbits suffice since both generators are finite permutations."""
    unseen = set(range(len(a)))
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            x = stack.pop()
            for y in (a[x], b[x]):
                if y in unseen:
                    unseen.remove(y)
                    stack.append(y)
    return count


def enumerate_pairs(lengths):
    # One permutation per type suffices by simultaneous conjugation.
    pi = []
    for length in lengths:
        start = len(pi)
        pi.extend(range(start + 1, start + length))
        pi.append(start)
    n = len(pi)
    counts = [0] * (n + 1)
    for a in permutations(range(n)):
        inverse = [0] * n
        for x, y in enumerate(a):
            inverse[y] = x
        b = tuple(inverse[y] for y in pi)
        counts[orbit_count(a, b)] += 1
    return tuple(counts)


def main():
    total_types = total_pairs = 0
    for n in range(8):
        rows = {}
        for lengths in cycle_types(n, n):
            observed = enumerate_pairs(lengths)
            expected = formula(lengths)
            if observed != expected or sum(observed) != factorial(n):
                raise AssertionError((lengths, observed, expected))
            rows[lengths] = observed
        if n == 0 and rows != {(): (1,)}:
            raise AssertionError(rows)
        if n == 5:
            if rows != {t: (0,) + values for t, values in MO_TABLE.items()}:
                raise AssertionError(rows)
            print("MathOverflow 295285: all seven rows match for k = 1,...,5")
            for t in MO_TABLE:
                print(f"  {t!s:16}  {rows[t][1:]}")
        pairs = len(rows) * factorial(n)
        total_types += len(rows)
        total_pairs += pairs
        print(f"n={n}  cycle types={len(rows):2}  ordered pairs={pairs:5}  PASS")
    print(f"PASS: {total_types} cycle types and {total_pairs} ordered pairs")


if __name__ == "__main__":
    main()
