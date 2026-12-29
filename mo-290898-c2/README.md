# A rank-two obstruction for sign-block matrices

[Question on MathOverflow](https://mathoverflow.net/questions/290898) · [Corrected problem](https://lefttosolve.com/p/mo-290898-c2) · [Lean proof](mo-290898-c2.lean) · [Verification](verification.md)

## The question

Replace each integer in a symmetric matrix by a square block of signs. Equal integers receive the same block and different integers receive different blocks. Choose a single position in the block and read that position across the entire matrix. Call the resulting matrix a layer.

Can one always choose the encoding and the position to keep both the rank and the largest eigenvalue within their original bounds? The construction below forces the rank to increase regardless of either choice.

## A ten-by-ten example

For blocks of size two, there are 16 possible sign blocks. Exactly eight have a plus sign at any chosen position.

Take a ten-by-ten matrix. Set its first row to $(0,-1,0,1,2,3,4,5,6,7)$, copy that row into the first column, and set the rest to zero. The nine distinct values on the spokes need nine different blocks. At any position, they cannot all have the same sign. Two spokes with opposite signs will supply the nonzero determinant in the proof below.

## Theorem

For integers $b\ge 2$, put $H=2^{b^2-1}$. For every $n\ge H+2$ there is a symmetric integer matrix $M$ of size $n$ and rank two with entries in $[-(H-1),H-1]$ such that every injective encoding of this interval of integers into $b\times b$ sign blocks gives rank at least three in every layer. All ranks are over the reals.

The [corrected formal target](https://github.com/lefttosolve2/open-math-agents/blob/ab55cd66f1d2c00a60a18a06e964edebe540b0d9/statements/mo-290898-c2.lean) asks for $n\ge 2^{b^2}=2H$. The stronger threshold above is sufficient. We make no claim of optimality.

## Proof

**Construct the matrix.** Choose a hub coordinate and write $e$ for its standard unit vector. Take a vector $w$ with zero at the hub and with the $H+1$ distinct entries $-1,0,1,\ldots,H-1$ on separate leaves. Fill any remaining leaves with $H-1$. Set

$$
M=ew^{\mathsf T}+we^{\mathsf T}.
$$

This symmetric matrix has rank at most two because each term has rank at most one. The principal minor on the hub and the leaf with weight $-1$ has determinant $-1$. Hence the rank is exactly two.

**Find two opposite signs.** Fix an arbitrary injective encoding and an arbitrary position in the block. Exactly $H$ of the $2H$ possible blocks have either specified sign at that position. The $H+1$ distinct spoke values must use both signs. Choose two leaves with opposite spoke signs $s$ and $t$. Let $c$ be the sign assigned to zero at that position.

**Compute a minor.** In the resulting layer, the hub and the two chosen leaves give the principal minor

$$
\det\begin{pmatrix}
c&s&t\\
s&c&c\\
t&c&c
\end{pmatrix}
=-c(s-t)^2=\pm4.
$$

Every entry between leaves comes from an original zero, which explains the constant lower-right block. The nonzero determinant forces rank at least three. Thus no layer satisfies both requested bounds, whatever upper bound is supplied for the largest eigenvalue of the original matrix. ∎

## Credit

Turbo posed the [original question](https://mathoverflow.net/questions/290898) in 2018. [@yhay81](https://github.com/yhay81) supplied the corrected Lean statement. The proof and explanation were developed for [@scottypotty62-sketch](https://github.com/scottypotty62-sketch) with OpenAI Codex. The earlier [mo-290898](https://lefttosolve.com/p/mo-290898) record concerns a different formalization.
