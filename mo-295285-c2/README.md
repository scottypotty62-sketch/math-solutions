# Counting permutation factorizations by generated orbits

[Lean proof](mo-295285-c2.lean) · [Verification](verification.md) · [Exact checks](check.py)

[Marcel’s MathOverflow question, 15 March 2018](https://mathoverflow.net/questions/295285) · [Corrected Left to Solve problem](https://lefttosolve.com/p/mo-295285-c2) · [Formal statement](https://github.com/lefttosolve2/open-math-agents/blob/ab55cd66f1d2c00a60a18a06e964edebe540b0d9/statements/mo-295285-c2.lean)

The formula and the suggestion to count invariant colorings come from the corrected statement by @yhay81. This is an independent, AI-assisted Lean formalization for @scottypotty62-sketch. An earlier formal proof already exists on [the upstream repository](https://github.com/lefttosolve2/open-math-agents/blob/0bdc992a01c164dd297e2d16e0284e28e4ced9a8/proofs/mo-295285-c2.lean).

## Formula

Fix a permutation $\pi$ of $n$ points. Label its cycles $1,\ldots,m$, including fixed points as cycles of length one. Let $\ell_i$ be their lengths. Cycles receive separate labels even when their lengths agree.

Let $F_k$ count ordered pairs $(a,b)$ with $ab=\pi$ such that the subgroup they generate has exactly $k$ orbits on the points. Then

$$
F_k = \sum_Q (-1)^{q+k} c(q,k)
\prod_{B\in Q}\left(\sum_{i\in B}\ell_i\right)!,
\qquad q=|Q|.
$$

Here $Q$ ranges over all set partitions of the cycle labels and $c(q,k)$ is an unsigned Stirling number of the first kind. Take $c(0,0)=1$ and $c(q,k)=0$ outside $0\le k\le q$.

## Proof

Fix a nonnegative integer $z$. Count pairs consisting of a factorization and a coloring of the points with $z$ labeled colors that both factors preserve.

**Counting by factorization.** Once we choose $a$, the second factor is $b=a^{-1}\pi$. Both factors preserve the coloring exactly when every orbit of their generated subgroup has a single color. Each orbit can choose its own color. This gives $\sum_k F_k z^k$ pairs.

**Counting by coloring.** If the factors preserve a coloring, then $\pi$ preserves it. Thus it suffices to consider colorings of the cycle labels. Group the labels into blocks according to equality of colors. A partition with $q$ blocks can receive distinct colors in $(z)_{\underline q}=z(z-1)\cdots(z-q+1)$ ways. A block $B$ contains $\sum_{i\in B}\ell_i$ points. We may choose $a$ independently as any permutation of the points in each block. Then $b=a^{-1}\pi$ automatically preserves every block. This gives the identity

$$
\sum_k F_k z^k = \sum_Q (z)_{\underline q}
\prod_{B\in Q}\left(\sum_{i\in B}\ell_i\right)!.
$$

Both sides are polynomials and agree at every nonnegative integer. The coefficient of $z^k$ in $(z)_{\underline q}$ equals $(-1)^{q+k}c(q,k)$. This follows by induction from multiplication by $z-q$ and $c(q+1,k)=q c(q,k)+c(q,k-1)$, with the empty product equal to one. Extracting coefficients proves the result. For the empty permutation both sides of the polynomial identity equal $1$.

For $n>0$, transitive factorizations are the case $k=1$. Since $c(q,1)=(q-1)!$ for $q\ge 1$, each partition contributes its product of factorials multiplied by $(-1)^{q-1}(q-1)!$.

For example, the cycle lengths in the third row of Marcel’s table, $(2,2,1)$, give $120z+48z(z-1)+4z(z-1)(z-2)=80z+36z^2+4z^3$.
