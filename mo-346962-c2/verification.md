# Verifying symmetry of pentadiagonal matrices

[Corrected statement](https://github.com/lefttosolve2/open-math-agents/blob/c4641b686b0edb2218f8da072b7e1d8c3fa59a88/statements/mo-346962-c2.lean) · [Earlier proof](https://github.com/lefttosolve2/open-math-agents/blob/cca644da71e2998a953caab01ee8ecc875c8bd42/proofs/mo-346962-c2.lean) · [Left to Solve record](https://lefttosolve.com/p/mo-346962-c2) · [Our proof](mo-346962-c2.lean)

The corrected statement and the earlier proof are credited to [@yhay81](https://github.com/yhay81). This alternative was prepared for [@scottypotty62-sketch](https://github.com/scottypotty62-sketch) with OpenAI Codex. This revision retains parts of the linked source under [Apache-2.0](LICENSE). The [original notices](NOTICE) are included. The mathematical notes identify each change. The two concluding deductions about positive entries and arbitrary graphs are outside the formal theorem.

## What passed locally

On December 28, 2026, the project checker accepted `OMA.solution` against `OMA.S_mo_346962_c2.main`. The lint and exact statement checks passed. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. External acceptance and record credit are separate.

The [length tool](https://github.com/lefttosolve2/open-math-agents/blob/73c128ad9fe9f307f394457a1a612cfa9ae2e57d/tools/prooflen.py) measured 12,477 effective characters, down from 17,980 in the earlier proof (30.6% shorter). Its attribution check also passed.

| Input | SHA-256 |
| --- | --- |
| Alternative proof | `cb2a1efa07bc9e9c6090606f2a2c784f9cc67bfa8b34325fe557063f6cd41d92` |
| Corrected statement | `c220a3b2c137172547142125b17e076026858ca012c716442fc3a713e89c36da` |
| Earlier proof | `3adaaec9272b99f88c15fa1868f0a903c94b99c982565b189c9a6673b407b3ab` |

## Reproduction

Run `python3 -I check.py` in this directory with Python 3.10 or newer. The [expected output](results.txt) is included. Run `python3 -I forest.py` for the separate graph examples. The forest checks use sample edge weights.

Both matrix constructions for every size from 3 through 32, including checks on 1,020 symmetric tridiagonal basis matrices. A separate test covers all labeled simple graphs through five vertices. These finite tests supplement the Lean proof.

For Lean, use a disposable [project checkout](https://github.com/lefttosolve2/open-math-agents/tree/73c128ad9fe9f307f394457a1a612cfa9ae2e57d) at the comparison revision, with [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53), [Mathlib](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474) and Lean 4.33.1. Prepare the checkout following the [project guide](https://github.com/lefttosolve2/open-math-agents/blob/73c128ad9fe9f307f394457a1a612cfa9ae2e57d/VERIFY.md). Run the commands below from this solution directory with `LTS` set to the prepared checkout. The script checks the original file before replacing its copy in that checkout.

```bash
(
  set -eu
  : "${LTS:?Set LTS to the disposable checkout}"
  candidate="$PWD/mo-346962-c2.lean"
  cd "$LTS"
  file="proofs/mo-346962-c2.lean"
  test "$(git hash-object "$file")" = "cdf79b34f6de4da58a4affa54fdf83b0a6afc66b"
  test "$(git hash-object statements/mo-346962-c2.lean)" = "11455d6278c184ddaa988337d329f931e042de5d"
  python3 tools/prooflen.py --check-headers "$file" "$candidate"
  python3 tools/prooflen.py "$file" "$candidate"
  cp "$candidate" "$file"
  OMA_LINT_MERGED=1 bash tools/check.sh "$file"
)
```
