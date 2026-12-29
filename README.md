# Math solutions

Mathematical arguments and machine-checked Lean proofs by [@scottypotty62-sketch](https://github.com/scottypotty62-sketch), with AI assistance from OpenAI Codex.

## Sign-block matrices

Can we encode each integer in a symmetric matrix by a different square of plus and minus signs, then read the same position in each square without increasing the rank or the largest eigenvalue?

**No.** A weighted star gives a matrix of rank two for which every possible choice produces rank at least three. The construction also works in smaller dimensions than the corrected problem requests.

[Read the argument](mo-290898-c2/README.md) · [Lean proof](mo-290898-c2/mo-290898-c2.lean) · [Verification](mo-290898-c2/verification.md) · [Left to Solve record](https://lefttosolve.com/p/mo-290898-c2)

The proof passed the Left to Solve checker locally on December 28, 2026. The linked problem page tracks external review and credit.

## Shorter proofs for three corrected statements

These Lean files passed the Left to Solve checker locally on December 28, 2026. [@yhay81](https://github.com/yhay81) supplied the corrected statements and earlier proofs. The permutation and stochastic proofs are independent formalizations. The pentadiagonal proof adapts the previous Apache-licensed proof. Each verification page identifies the exact statement and the earlier proof.

### Permutation factorizations

Count factorizations by coloring permutation cycles, then read off a polynomial coefficient.

[Argument](mo-295285-c2/README.md) · [Lean proof](mo-295285-c2/mo-295285-c2.lean) · [Verification](mo-295285-c2/verification.md) · [Left to Solve](https://lefttosolve.com/p/mo-295285-c2)

### Symmetry of pentadiagonal matrices

A Jordan chain rules out similarity to a symmetric matrix. An integer example separates arbitrary symmetrizers from lower bidiagonal ones.

[Argument](mo-346962-c2/README.md) · [Lean proof](mo-346962-c2/mo-346962-c2.lean) · [Verification](mo-346962-c2/verification.md) · [Left to Solve](https://lefttosolve.com/p/mo-346962-c2)

### Stochastic mixing and stability

The printed coordinate order admits an expanding eigenvector for every positive step. Matching coordinates by node gives a sharp uniform interval.

[Argument](mo-231678-c2/README.md) · [Lean proof](mo-231678-c2/mo-231678-c2.lean) · [Verification](mo-231678-c2/verification.md) · [Left to Solve](https://lefttosolve.com/p/mo-231678-c2)

## Related work

Research on [Erdős problem 128](https://github.com/scottypotty62-sketch/erdos-128) is maintained separately.
