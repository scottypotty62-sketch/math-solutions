# When does a stochastic mixing step preserve contraction?

[Lean proof](mo-231678-c2.lean) · [Verification](verification.md) · [Exact checks](check.py)

[Original MathOverflow question](https://mathoverflow.net/questions/231678) · [Corrected statement](https://lefttosolve.com/p/mo-231678-c2)

The problem combines a block diagonal update $B$ with a stochastic mixing matrix $A$. The order of the coordinates matters. The two interpretations can give opposite answers.

The [question author confirmed positive definiteness](https://mathoverflow.net/questions/231678#comment573109_231678). Take $N$ nodes, each with $M=m+1$ coordinates, and write $R_k$ for the Hermitian positive definite matrix on node $k$. Set $B_k=I-\mu R_k$ and $B=\operatorname{diag}(B_0,\ldots,B_{N-1})$. Number all coordinates starting at zero. Take $\mu\in\mathbb R$. The matrix $G\in\mathbb R^{N\times N}$ has nonnegative real entries and every row sums to one. All spectral radii are taken over the complex numbers.

## 1. Printed order

In the printed order $A=\operatorname{diag}(G\otimes I_m,I_N)$. Its first $Nm$ coordinates are indexed by $km+j$ with $0\le j<m$, while the blocks of $B$ start at $k(m+1)$. Suppose $N\ge2$ and $m\ge1$.

Give every row of $G$ the same strictly positive weights

$$
p_\ell=\frac34\mathbf{1}_{\ell=0}+\frac1{4N}.
$$

Let $v=2e_0-4e_m$ in $\mathbb C^{m+1}$ and take $R_0=I+vv^*$, $R_k=I$ for $k>0$. The added term is positive semidefinite, so every block is positive definite.

Take the vector $x$ equal to one at indices $0,m,2m,\ldots,(N-1)m$ and zero elsewhere. The first block has ones at $0$ and $m$, giving $v^*x_0=-2$ for its restriction $x_0$. Applying $\operatorname{diag}(R_k)$ therefore changes its first two nonzero entries to $-3$ and $9$. All later ones remain unchanged.

The first $Nm$ coordinates of this result vanish except at multiples of $m$, and its last $N$ coordinates vanish. Applying $A$ replaces every entry at those multiples by the same weighted average

$$
-3p_0+9p_1+\sum_{\ell=2}^{N-1}p_\ell
= -2+\frac1N.
$$

Since $Ax=x$, we have

$$
ABx=\left(1+\mu\left(2-\frac1N\right)\right)x.
$$

This eigenvalue is strictly larger than one for every $\mu>0$. Neither $G$ nor the $R_k$ depends on $\mu$. When $N=1$ or $m=0$ the mixing matrix is the identity, explaining the lower bounds on both parameters in this construction.

## 2. Node order

Here $A$ mixes the first $m$ coordinates of each node with the rows of $G$, leaving its final coordinate at that node unchanged. Fix $N\ge1$ and $m\ge0$. Then $\rho(AB)<1$ for every admissible $G$ exactly when

$$
0<\mu<\frac{2}{\max_{k,i}\lambda_i(R_k)}.
$$

**Necessity.** Set $G=I$. Each eigenvector of $R_k$, extended by zero outside that node, gives eigenvalue $1-\mu\lambda_i(R_k)$ for $AB$. Its absolute value must be strictly less than one. The eigenvalues of each $R_k$ are positive, so the stated condition follows.

**Sufficiency.** The spectral theorem gives $\|B_k u\|_2<\|u\|_2$ for every nonzero $u$. Indeed, the squared norm in an orthonormal eigenbasis is a sum in which each squared coefficient is multiplied by $(1-\mu\lambda_i(R_k))^2<1$.

Suppose $ABx=zx$ with $x\ne0$ and $|z|\ge1$. Write $y=Bx$, and split each block as $x_k=(u_k,s_k)$ and $y_k=(w_k,t_k)$ with the last coordinate written separately. Then

$$
z u_k=\sum_\ell G_{k\ell}w_\ell,\qquad t_k=z s_k.
$$

At every nonzero block the strict norm inequality and $|t_k|\ge|s_k|$ give $\|w_k\|_2<\|u_k\|_2$. At a zero block both vectors vanish. In particular, $\max_k\|u_k\|_2>0$, so $\max_k\|w_k\|_2<\max_k\|u_k\|_2$. But by the triangle inequality,

$$
|z|\max_k\|u_k\|_2\le\max_k\|w_k\|_2.
$$

This is impossible. Every eigenvalue is inside the open unit disk. The argument includes $m=0$, when a nonzero block would already contradict the strict norm inequality with the last coordinate retained.

The range is uniform over all stochastic $G$ with the positive definite blocks fixed. A particular $G$ can permit additional step sizes. For instance, let $N=2$, $m=1$, $R_0=\operatorname{diag}(3,1)$, $R_1=I$ and give both rows of $G$ the weights $(0,1)$. At $\mu=1$, $B$ has just one nonzero entry, at the first coordinate of node zero. Both rows of $G$ ignore that node, hence $AB=0$ even though the uniform upper limit is $2/3$.

The corrected Lean target and its two coordinate conventions are credited to @yhay81. The argument here was developed for @scottypotty62-sketch with AI assistance.
