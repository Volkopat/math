# Rational_variety

| | |
|---|---|
| Problem | `NoetherProblem.noether_problem` — https://lefttosolve.com/p/NoetherProblem.noether_problem |
| Source | Wikipedia — https://en.wikipedia.org/wiki/Rational_variety |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-27, pull request https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/12276 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 28 |

## Problem as listed

> The **Noether Problem**: let `L` be the field of rational functions in `n`
> indeterminates over `K`, and let `G` be a finite group permuting these indeterminates.
> Is the fixed field `L^G` a rational extension of `K`, i.e. does `L/K` have the Noether property?
> 
> Solution: False.

## Formal statement (Lean 4)

```lean
theorem noether_problem : ¬ ∀ (K L ι : Type)
    [Field K] [Field L] [Fintype ι] [Algebra K L] [IsRationalExtension K L ι],
    HasNoetherProperty K L ι
```

## Files

- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Rational_variety. Left to Solve, problem NoetherProblem.noether_problem. https://github.com/Volkopat/math/tree/main/results/NoetherProblem.noether_problem . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_noetherproblem_noether_problem,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Rational\_variety},
  year         = {2026},
  howpublished = {Left to Solve, problem NoetherProblem.noether\_problem},
  url          = {https://github.com/Volkopat/math/tree/main/results/NoetherProblem.noether_problem},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem NoetherProblem.noether\_problem, pull request 12276.}
}
```
