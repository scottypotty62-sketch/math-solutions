"""Exact finite regression checks for mo-231678-c2. Run with Python 3."""
from fractions import Fraction as Q


def basis(d, i):
    return tuple(Q(int(j == i)) for j in range(d))


def scale(a, x):
    return tuple(a * t for t in x)


def mix(G, m, x, node):
    """Apply A in the specified convention, retaining all unmixed entries."""
    N = len(G)
    assert len(x) == N * (m + 1)
    stride = m + int(node)
    y = list(x)
    for k, row in enumerate(G):
        for j in range(m):
            y[k * stride + j] = sum(a * x[l * stride + j] for l, a in enumerate(row))
    return tuple(y)


def check(N, m):
    d = N * (m + 1)
    p = tuple(Q(3, 4) * (i == 0) + Q(1, 4 * N) for i in range(N))
    assert min(p) > 0 and sum(p) == 1
    G = (p,) * N
    I = tuple(basis(N, i) for i in range(N))
    # Zero-extend v outside block 0. If m = 0 the two terms coincide.
    v = tuple(2 * a - 4 * b for a, b in zip(basis(d, 0), basis(d, m)))

    def R(x):
        inner = sum(a * b for a, b in zip(v, x))
        return tuple(a + inner * b for a, b in zip(x, v))

    def B(mu, x):
        return tuple(a - mu * b for a, b in zip(x, R(x)))

    # The extreme eigenvalue of I + vv* is L. Identity mixing tests sharpness.
    L = 1 + sum(t * t for t in v)
    assert L == (21 if m else 5) and R(v) == scale(L, v)
    for mu in (Q(-1), Q(0), 1 / L, 2 / L, Q(1)):
        assert mix(I, m, B(mu, v), True) == scale(1 - mu * L, v)
        assert (abs(1 - mu * L) < 1) == (0 < mu < 2 / L)
    if N == 1 or m == 0:
        for i in range(d):
            e = basis(d, i)
            assert mix(G, m, e, False) == mix(G, m, e, True) == e
        return

    x = tuple(Q(int(i < N * m and i % m == 0)) for i in range(d))
    assert R(x)[0] == -3 and R(x)[m] == 9
    slope = 2 - Q(1, N)
    # Check both coefficients of the affine identity ABx = (1 + mu*slope)x.
    assert mix(G, m, x, False) == x
    assert mix(G, m, R(x), False) == scale(-slope, x)
    for mu in (Q(1, 84), Q(1, 21), Q(1, 11), Q(2, 21), Q(1)):
        printed = mix(G, m, B(mu, x), False)
        node = mix(G, m, B(mu, x), True)
        assert printed == scale(1 + mu * slope, x)
        assert printed[m] > 1 and node[m] == 1 - 9 * mu < 1


def fixed_example():
    # R0 = diag(3,1), R1 = I, mu = 1. The chosen G kills the entire image of B.
    for i in range(4):
        e = basis(4, i)
        y = tuple(a * b for a, b in zip(e, (-2, 0, 0, 0)))
        assert mix(((0, 1), (0, 1)), 1, y, True) == (0,) * 4
        assert mix(((1, 0), (0, 1)), 1, y, True) == scale(-2 if i == 0 else 0, e)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    for n in range(1, 6):
        for width in range(5):
            check(n, width)
    print("PASS  25 parameter pairs (N = 1..5, m = 0..4), identity mixing and step endpoints")
    print("PASS  9 identity-order corner cases, checked on every basis vector")
    print("PASS  16 printed-order eigenvector identities, plus 80 coordinate-order comparisons")
    fixed_example()
    print("PASS  fixed-G example at mu = 1 on all 4 basis vectors")
