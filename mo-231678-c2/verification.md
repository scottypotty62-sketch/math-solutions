# Verifying stochastic mixing and stability

[Corrected statement](https://github.com/lefttosolve2/open-math-agents/blob/ab55cd66f1d2c00a60a18a06e964edebe540b0d9/statements/mo-231678-c2.lean) · [Earlier proof](https://github.com/lefttosolve2/open-math-agents/blob/0bdc992a01c164dd297e2d16e0284e28e4ced9a8/proofs/mo-231678-c2.lean) · [Left to Solve record](https://lefttosolve.com/p/mo-231678-c2) · [Our proof](mo-231678-c2.lean)

The corrected statement and the earlier proof are credited to [@yhay81](https://github.com/yhay81). This alternative was prepared for [@scottypotty62-sketch](https://github.com/scottypotty62-sketch) with OpenAI Codex. The Lean implementation was developed independently from the corrected statement. The source of the formula or problem setup is identified in the mathematical notes.

## What passed locally

On December 28, 2026, the project checker accepted `OMA.solution` against `OMA.S_mo_231678_c2.main`. The lint and exact statement checks passed. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. External acceptance and record credit are separate.

The [length tool](https://github.com/lefttosolve2/open-math-agents/blob/73c128ad9fe9f307f394457a1a612cfa9ae2e57d/tools/prooflen.py) measured 9,118 effective characters, down from 13,203 in the earlier proof (30.9% shorter). Its attribution check also passed.

| Input | SHA-256 |
| --- | --- |
| Alternative proof | `9c29522a6ac952021ccaf726b342f9c375c8cf08abef2569d5b2e3dbeded4ac8` |
| Corrected statement | `019ac26d904b0b14cf8e72dc40816da83837091b4259cbb81ad3e09146376c24` |
| Earlier proof | `edd6d0f2940da9816e1ea14bc7fb1d4d368dc9d9b61b705b30ff3bcef2b614ac` |

## Reproduction

Run `python3 -I check.py` in this directory with Python 3.10 or newer. The [expected output](results.txt) is included.

Twenty-five parameter pairs, including nine degenerate cases, sixteen affine eigenvalue identities, eighty coordinate-order comparisons and the fixed-matrix example. These finite tests supplement the Lean proof.

For Lean, use a disposable [project checkout](https://github.com/lefttosolve2/open-math-agents/tree/73c128ad9fe9f307f394457a1a612cfa9ae2e57d) at the comparison revision, with [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53), [Mathlib](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474) and Lean 4.33.1. Prepare the checkout following the [project guide](https://github.com/lefttosolve2/open-math-agents/blob/73c128ad9fe9f307f394457a1a612cfa9ae2e57d/VERIFY.md). Run the commands below from this solution directory with `LTS` set to the prepared checkout. The script checks the original file before replacing its copy in that checkout.

```bash
(
  set -eu
  : "${LTS:?Set LTS to the disposable checkout}"
  candidate="$PWD/mo-231678-c2.lean"
  cd "$LTS"
  file="proofs/mo-231678-c2.lean"
  test "$(git hash-object "$file")" = "36d14ca3c94c5eefe75b9287e361fd6ec74dde15"
  test "$(git hash-object statements/mo-231678-c2.lean)" = "4844f43f602af9d703df4280905219aef6a417a3"
  python3 tools/prooflen.py --check-headers "$file" "$candidate"
  python3 tools/prooflen.py "$file" "$candidate"
  cp "$candidate" "$file"
  OMA_LINT_MERGED=1 bash tools/check.sh "$file"
)
```
