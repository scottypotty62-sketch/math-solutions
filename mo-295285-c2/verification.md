# Verifying permutation factorizations

[Corrected statement](https://github.com/lefttosolve2/open-math-agents/blob/ab55cd66f1d2c00a60a18a06e964edebe540b0d9/statements/mo-295285-c2.lean) · [Earlier proof](https://github.com/lefttosolve2/open-math-agents/blob/0bdc992a01c164dd297e2d16e0284e28e4ced9a8/proofs/mo-295285-c2.lean) · [Left to Solve record](https://lefttosolve.com/p/mo-295285-c2) · [Our proof](mo-295285-c2.lean)

The corrected statement and the earlier proof are credited to [@yhay81](https://github.com/yhay81). This alternative was prepared for [@scottypotty62-sketch](https://github.com/scottypotty62-sketch) with OpenAI Codex. The Lean implementation was developed independently from the corrected statement. The source of the formula or problem setup is identified in the mathematical notes.

## What passed locally

On December 28, 2026, the project checker accepted `OMA.solution` against `OMA.S_mo_295285_c2.main`. The lint and exact statement checks passed. The only reported axioms were `propext`, `Classical.choice` and `Quot.sound`. External acceptance and record credit are separate.

The [length tool](https://github.com/lefttosolve2/open-math-agents/blob/73c128ad9fe9f307f394457a1a612cfa9ae2e57d/tools/prooflen.py) measured 8,904 effective characters, down from 11,299 in the earlier proof (21.2% shorter). Its attribution check also passed.

| Input | SHA-256 |
| --- | --- |
| Alternative proof | `1295f4e47d4fc764d0939aff853a34f10ff0a5e1a42c73617b6de7a4dbc16e01` |
| Corrected statement | `d2a65256a725f5016f409b456d2f5b027604bdae7c0d8cbe139ae5c2aec1baa3` |
| Earlier proof | `f353d8851ff6a4fe673ab8807d8987e318d55eeeafeba4394b09e20d174887fb` |

## Reproduction

Run `python3 -I check.py` in this directory with Python 3.10 or newer. The [expected output](results.txt) is included.

Every cycle type through seven points, including the empty permutation, and all seven rows in the original table. The test enumerates 84,504 ordered pairs. These finite tests supplement the Lean proof.

For Lean, use a disposable [project checkout](https://github.com/lefttosolve2/open-math-agents/tree/73c128ad9fe9f307f394457a1a612cfa9ae2e57d) at the comparison revision, with [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53), [Mathlib](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474) and Lean 4.33.1. Prepare the checkout following the [project guide](https://github.com/lefttosolve2/open-math-agents/blob/73c128ad9fe9f307f394457a1a612cfa9ae2e57d/VERIFY.md). Run the commands below from this solution directory with `LTS` set to the prepared checkout. The script checks the original file before replacing its copy in that checkout.

```bash
(
  set -eu
  : "${LTS:?Set LTS to the disposable checkout}"
  candidate="$PWD/mo-295285-c2.lean"
  cd "$LTS"
  file="proofs/mo-295285-c2.lean"
  test "$(git hash-object "$file")" = "085f68aa20f5ea4b769182b015b361b0e3b215bf"
  test "$(git hash-object statements/mo-295285-c2.lean)" = "bfc4945b207d9f3fc39c736d09ec9f7de69adbbc"
  python3 tools/prooflen.py --check-headers "$file" "$candidate"
  python3 tools/prooflen.py "$file" "$candidate"
  cp "$candidate" "$file"
  OMA_LINT_MERGED=1 bash tools/check.sh "$file"
)
```
