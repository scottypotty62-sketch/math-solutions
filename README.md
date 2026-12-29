# Math solutions

Mathematical arguments and machine-checked Lean proofs by [@scottypotty62-sketch](https://github.com/scottypotty62-sketch), with AI assistance from OpenAI Codex.

## Sign-block matrices

Can we encode each integer in a symmetric matrix by a different square of plus and minus signs, then read the same position in each square without increasing the rank or the largest eigenvalue?

**No.** A weighted star gives a matrix of rank two for which every possible choice produces rank at least three. The construction also works in smaller dimensions than the corrected problem requests.

[Read the argument](mo-290898-c2/README.md) · [Lean proof](mo-290898-c2/mo-290898-c2.lean) · [Verification](mo-290898-c2/verification.md) · [Left to Solve record](https://lefttosolve.com/p/mo-290898-c2)

The proof passed the Left to Solve checker locally on December 28, 2026. The linked problem page tracks external review and credit.

## Related work

Research on [Erdős problem 128](https://github.com/scottypotty62-sketch/erdos-128) is maintained separately.
