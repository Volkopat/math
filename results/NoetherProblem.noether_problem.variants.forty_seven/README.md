# Rational_variety — forty seven

| | |
|---|---|
| Problem | `NoetherProblem.noether_problem.variants.forty_seven` — https://lefttosolve.com/p/NoetherProblem.noether_problem.variants.forty_seven |
| Source | Wikipedia — https://en.wikipedia.org/wiki/Rational_variety |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-27, pull request https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/12275 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 17 |

## Problem as listed

> One can find a counterexample to the Noether Problem's claim by considering a
> group permuting the 47 indeterminates of a rational function field.

## Formal statement (Lean 4)

```lean
theorem noether_problem.variants.forty_seven :
    ∃ (K L ι : Type)
    (_ :  Field K) (_ : Field L) (_ : Fintype ι) (_ : Algebra K L)
    (_ : IsRationalExtension K L ι),
    Fintype.card ι = 47 ∧ ¬ HasNoetherProperty K L ι
```

## Files

- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Rational_variety — forty seven. Left to Solve, problem NoetherProblem.noether_problem.variants.forty_seven. https://github.com/Volkopat/math/tree/main/results/NoetherProblem.noether_problem.variants.forty_seven . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_noetherproblem_noether_problem_variants_forty_seven,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Rational\_variety — forty seven},
  year         = {2026},
  howpublished = {Left to Solve, problem NoetherProblem.noether\_problem.variants.forty\_seven},
  url          = {https://github.com/Volkopat/math/tree/main/results/NoetherProblem.noether_problem.variants.forty_seven},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem NoetherProblem.noether\_problem.variants.forty\_seven, pull request 12275.}
}
```
