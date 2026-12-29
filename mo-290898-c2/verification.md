# Verifying the matrix proof

The Lean theorem is named `OMA.solution`. Its type is taken directly from `OMA.S_mo_290898_c2.main`. The stronger theorem `StarLayer.star` gives the smaller dimension threshold.

## Local result on December 28, 2026

| Check | Result |
| --- | --- |
| Left to Solve checker | `accepted` locally |
| Statement guard | Passed |
| Lint errors | None |
| Lean version | 4.33.1 |
| Axioms reported | `propext`, `Classical.choice`, `Quot.sound` |

The checker used the [corrected statement](https://github.com/lefttosolve2/open-math-agents/blob/ab55cd66f1d2c00a60a18a06e964edebe540b0d9/statements/mo-290898-c2.lean), [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53) and [Mathlib](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474).

| File | SHA-256 |
| --- | --- |
| Proof | `5b2b104bbada74e30ba35932a2ba643994118225a9d09ba54483ababaf36ed44` |
| Statement | `c6999d737a4e388415c58c590d8d94296cc2e0964f87b5d8589d51e12d68be6c` |

## Repeat the check

Prepare a clean Left to Solve checkout with the pinned dependencies according to its [verification guide](https://github.com/lefttosolve2/open-math-agents/blob/main/VERIFY.md). The proof imports a generated statement module, so it needs that project environment.

From the root of this portfolio, set `LTS` to the path of that checkout and run the following commands in Bash. The temporary file is removed when the check finishes. An existing proof in the checkout is used only if its bytes match this copy.

```bash
(
  set -eu
  : "${LTS:?Set LTS to the prepared checkout}"
  target=proofs/mo-290898-c2.lean
  source_file="$PWD/mo-290898-c2/mo-290898-c2.lean"
  cd "$LTS"
  if test -e "$target"; then
    cmp "$source_file" "$target"
  else
    mkdir -p proofs
    cp "$source_file" "$target"
    trap 'rm -f "$target"' EXIT
  fi
  bash tools/check.sh "$target"
)
```

A local pass verifies the formal proof against the specified statement. The [official record](https://lefttosolve.com/p/mo-290898-c2) tracks submission, external review, and attribution separately.
