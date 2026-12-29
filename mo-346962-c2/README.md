# Symmetry of pentadiagonal matrices

[Lean proof](mo-346962-c2.lean) · [Verification](verification.md) · [Exact checks](check.py)

[MathOverflow question](https://mathoverflow.net/questions/346962) · [Corrected problem](https://lefttosolve.com/p/mo-346962-c2) · [Earlier proof](https://github.com/lefttosolve2/open-math-agents/blob/cca644da71e2998a953caab01ee8ecc875c8bd42/proofs/mo-346962-c2.lean)

The corrected statement and previous Lean proof are due to @yhay81. The AI-assisted revision for @scottypotty62-sketch adapts the linked Apache-2.0 proof. It shortens the forward implication in part 1, uses a Jordan chain in part 2 and gives an explicit integer construction in part 3. It retains the converse in part 1, several helper lemmas and the idea of comparing corner entries in part 3. The last two observations are written deductions only.

A real matrix $T$ is pentadiagonal when $T_{ij}=0$ for $|i-j|>2$. Throughout, a symmetrizer means an invertible real matrix $P$ for which $P^{-1}TP$ is symmetric. Index the rows and columns from zero.

## 1. The exact criterion

A symmetrizer exists precisely when the minimal polynomial splits over the reals with no repeated root. Indeed, the spectral theorem gives a real eigenbasis for every symmetric matrix. Similarity transports that basis, so the minimal polynomial divides the product of the distinct linear factors indexed by the eigenvalues. Conversely, if the minimal polynomial is such a product, its pairwise coprime factors give a direct sum of eigenspaces by polynomial interpolation. The matrix having an eigenbasis as its columns gives a diagonal, hence symmetric, conjugate. The argument holds for any real square matrix, including the empty case with minimal polynomial one.

## 2. A small counterexample in every dimension

For $n\ge3$ direct all distance-one edges towards the larger index and distance-two edges towards the smaller index. Let $f_{ij}$ be the indicator of the arrow from $i$ to $j$. Every vertex has an outgoing edge, including the final one. Define

$$
d_i^+=\sum_j f_{ij},\qquad d_i^-=\sum_j f_{ji},\qquad
k_i=\frac{1+d_i^-}{d_i^+}.
$$

For $i\ne j$ put

$$
T_{ij}=\frac{k_i f_{ij}-f_{ji}}{j-i},\qquad T_{ii}=-\sum_{j\ne i}T_{ij}.
$$

An arrow from $i$ to $j$ gives $T_{ij}T_{ji}=k_i/(j-i)^2>0$. The only other off-diagonal entries are zero. Put $u_i=1$ and $w_i=i$. The rows sum to zero, and

$$
(Tw)_i=\sum_{j\ne i}T_{ij}(j-i)=k_i d_i^+-d_i^-=1.
$$

Thus $Tu=0$ and $Tw=u\ne0$. If $J=P^{-1}TP$ were symmetric, $x=P^{-1}u$ and $y=P^{-1}w$ would satisfy $Jx=0$ and $Jy=x$. Symmetry would give $\|x\|^2=\langle x,Jy\rangle=\langle Jx,y\rangle=0$, contradicting $x\ne0$.

For instance, in dimension three the construction gives

$$
T=\begin{pmatrix}
-3/2 & 2 & -1/2\\
1 & -3 & 2\\
-1 & 1 & 0
\end{pmatrix}.
$$

There is also a uniform integer version. Both degrees are at most two, so $4T$ has integer entries. The sum of the absolute off-diagonal entries of row $i$ in $T$ is at most $k_i d_i^+ + d_i^- = 1+2d_i^-\le 5$. Thus every entry of $4T$ has absolute value at most 20. This scaling preserves the obstruction. The bound is a consequence of the formula and is outside the Lean target.

## 3. A symmetrizable integer matrix with no lower bidiagonal symmetrizer

Let $B$ be the adjacency matrix of the path on $n\ge3$ vertices, so the first off-diagonals consist of ones and all remaining entries are zero. Take $R$ upper bidiagonal with ones on its diagonal and superdiagonal $2,2,1,1,\ldots$, truncated to length $n-1$. Set

$$
G=R^{\mathsf T}R,\qquad T=BG.
$$

The diagonal of $G$ starts with $1,5,5$ and continues with twos. Its first off-diagonals are $2,2,1,\ldots$. For each row $i$, the row of $T$ is the sum of the existing adjacent rows of $G$. Thus $T$ is pentadiagonal and strictly positive on both pairs of off-diagonals. It is symmetrized by $P=R^{-1}$ because $RTR^{-1}=RBR^{\mathsf T}$.

Suppose a lower bidiagonal $P$ also works. Then $S=PP^{\mathsf T}$ is positive definite and tridiagonal. The product $TS=P(P^{-1}TP)P^{\mathsf T}$ is symmetric. Let $p,q,z$ be the first three diagonal entries of $S$ and let $s=S_{01}, t=S_{12}$. Set $c=0$ for $n=3$ and $c=1$ for $n\ge4$. The leading corner of $T$ is

$$
\begin{pmatrix}
2&5&2\\
1&4&5\\
2&5&2+c
\end{pmatrix}.
$$

When $n\ge4$, $T_{13}=1$ and $T_{31}=2$. Comparing the $(0,3)$ and $(3,0)$ entries of $TS$ yields $2S_{23}=2s$. Therefore the extra contribution to $(TS)_{12}$ from the fourth row of $S$ is $cs$ in either dimension range. Comparing the $(0,1),(0,2),(1,2)$ entries with their transposes gives

$$
5q=p-2(t-s),\qquad
5(t-s)=2p-2z,\qquad
5q=5z+(2-c)(t-s).
$$

Eliminating $t-s$ gives $25q=p+4z=(4-2c)p+(21+2c)z$. Hence $(3-2c)p+(17+2c)z=0$, impossible since $p,z>0$ and $c\in\{0,1\}$.

## Two deductions outside the Lean target

**Strictly positive bands in part 2.** Let $D$ have diagonal $(-1)^i$ and zero off-diagonal entries. The matrix $21I-4DTD$ for the matrix $T$ of part 2 has integer entries from 1 to 41 at every position of distance at most two, and zero elsewhere. Indeed, conjugation flips the first band and preserves the second. The diagonal bound follows from the row estimate above. If this matrix were similar to a symmetric matrix, undoing the shift, scaling and conjugation would symmetrize $T$. Thus even positivity throughout the entire allowed band does not suffice.

**The graph criterion.** No novelty claim is intended.

Fix a finite simple graph and allow arbitrary real diagonal entries. Require the two entries across each edge to have positive product, and both entries across each nonedge to vanish. Every such matrix is similar over the reals to a symmetric matrix if and only if the graph is a forest.

For a forest, root each tree, give its root a positive scale and propagate scales by $p_j^2/p_i^2=T_{ji}/T_{ij}$ from parent $i$ to child $j$. There is a unique path to every vertex. The diagonal matrix with these scales symmetrizes $T$.

Conversely, in a component containing a cycle, orient that cycle cyclically. Give each vertex outside the cycle an outgoing edge towards a vertex closer to the cycle, then orient the remaining edges arbitrarily. The component has no sink. Use the construction in part 2 with any distinct real labels $w_i$ on this component, replacing $j-i$ by $w_j-w_i$. The same identities give a nonzero vector in both the image and kernel. Put symmetric entries on all other components and extend both vectors by zero. The contradiction with symmetry still holds.
