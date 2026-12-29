"""Exact finite checks for mo-346962-c2, parts 2 and 3 (Python 3.8+).

These tests exercise the two constructions. The Lean argument handles all
dimensions n >= 3. Here every matrix index starts at zero.
"""
from fractions import Fraction as F
from math import prod


def check(condition, *context):
    if not condition:
        raise AssertionError(context)


def check_bands(M, second_sign):
    """Both first diagonals are positive. Check both second diagonals too."""
    n = len(M)
    for i in range(n):
        for j in range(i + 1, n):
            x, y = M[i][j], M[j][i]
            if j - i > 2:
                check(x == y == 0, "outside bands", n, i, j, x, y)
            else:
                sign = 1 if j == i + 1 else second_sign
                check(x * y > 0 and sign * x > 0 and sign * y > 0,
                      "band signs", n, i, j, x, y)


def check_jordan(n):
    """Rebuild T from oriented edges, then multiply by the two chain vectors."""
    indices = range(n)
    f = [[int(j - i in (1, -2)) for j in indices] for i in indices]
    k = [F(1 + sum(col), sum(row)) for row, col in zip(f, zip(*f))]
    check(min(k) > 0, "nonpositive weight", n)
    T = [[(k[i] * f[i][j] - f[j][i]) / (j - i) if i != j else F(0)
          for j in indices] for i in indices]
    for i in indices:
        T[i][i] = -sum(T[i])
    check_bands(T, second_sign=-1)
    # Written strengthening. A diagonal sign change, scaling and shift
    # make all entries on the five allowed bands strictly positive integers.
    for i in indices:
        for j in indices:
            y = 21*int(i == j) - 4*(-1)**(i+j)*T[i][j]
            check(y.denominator == 1, "integral shift", n, i, j)
            check(1 <= y <= 41 if abs(i-j) <= 2 else y == 0,
                  "positive shifted bands", n, i, j, y)

    def apply(v):
        return [sum(a * b for a, b in zip(row, v)) for row in T]

    ones = [1] * n
    check(apply(ones) == [0] * n, "T*1", n)
    check(apply(indices) == ones, "T*w", n)


def transpose(A):
    return [list(col) for col in zip(*A)]


def multiply(A, B):
    cols = transpose(B)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in A]


def part3_matrix(n):
    """Build T from the path and an upper unit bidiagonal matrix."""
    indices = range(n)
    B = [[int(abs(i - j) == 1) for j in indices] for i in indices]
    superdiag = [2, 2] + [1] * (n - 3)
    I = [[int(i == j) for j in indices] for i in indices]
    R = [row[:] for row in I]
    for i, x in enumerate(superdiag):
        R[i][i + 1] = x
    # Inverse by the terminating geometric series in I-R.
    P = [[(-1)**(j-i) * prod(superdiag[i:j]) if i <= j else 0
          for j in indices] for i in indices]
    check(multiply(P, R) == I == multiply(R, P), "inverse", n)

    G = multiply(transpose(R), R)
    T = multiply(B, G)
    H = multiply(multiply(R, B), transpose(R))
    check(H == transpose(H), "R B R^T symmetric", n)
    check(multiply(R, T) == multiply(H, R), "R T = H R", n)
    check(multiply(multiply(R, T), P) == H, "similarity", n)
    check(multiply(G, T) == multiply(transpose(T), G), "G T = T^T G", n)
    check_bands(T, second_sign=1)

    c = int(n > 3)
    corner = [row[:3] for row in T[:3]]
    check(corner == [[2, 5, 2], [1, 4, 5], [2, 5, 2+c]], "corner", n)
    if c:
        check((T[1][3], T[3][1]) == (1, 2), "outer corner", n)
    return T


def check_corner(T):
    """Linear identities on a basis cover every symmetric tridiagonal S."""
    n = len(T)
    c = int(n > 3)
    count = 0
    for i in range(n):
        for j in range(i, min(i + 2, n)):
            S = [[0] * n for _ in range(n)]
            S[i][j] = S[j][i] = 1
            p, q, z = S[0][0], S[1][1], S[2][2]
            s, t = S[0][1], S[1][2]
            u = S[2][3] if c else 0
            d = t - s

            def skew(a, b):
                # The (a,b) entry of TS - (TS)^T.
                return sum(T[a][r]*S[r][b] - T[b][r]*S[r][a] for r in range(n))

            a, b = skew(0, 1), skew(0, 2)
            h = skew(0, 3) if c else 0
            check(h == 2*(u - c*s), "03", n, i, j)
            check(a == 5*q - p + 2*d, "01", n, i, j)
            check(b == 5*d - 2*p + 2*z, "02", n, i, j)
            # Subtract half the 03 equation to remove u when n > 3.
            g = skew(1, 2) - F(h, 2)
            check(g == 5*z + (2-c)*d - 5*q, "12", n, i, j)

            # All residuals vanish when TS is symmetric.
            left = 5*a - 2*b
            right = (2-c)*b - 5*g
            check(left == 25*q - p - 4*z, "first elimination", n, i, j)
            check(right == 25*q - (4-2*c)*p - (21+2*c)*z,
                  "second elimination", n, i, j)
            check(left - right == (3-2*c)*p + (17+2*c)*z, "difference", n, i, j)
            count += 1

    # For an invertible lower bidiagonal L, S = L L^T has p,z > 0.
    # The difference above would be strictly positive, contradicting zero.
    check(3-2*c > 0 and 17+2*c > 0, "strict positivity", n)
    check(count == 2*n - 1, "basis size", n)
    return count


def main():
    total = 0
    for n in range(3, 33):
        check_jordan(n)
        count = check_corner(part3_matrix(n))
        print(f"n={n:2}  Jordan PASS  integer similarity PASS  corner basis {count:2} PASS")
        total += count
    print("Part 2: first band +, second band -, positive products, T*1=0, T*w=1")
    print("Part 2 corollary: shifted band entries are integers in [1,41]")
    print("Part 3: both bands +, positive products, inverse, similarity, corner entries")
    print(f"Part 3: corner identities and eliminations on {total} basis elements")
    print("All 30 sizes passed with exact arithmetic.")


if __name__ == "__main__":
    main()
