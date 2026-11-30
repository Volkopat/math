# Step H1 of Erdős Problem 36 — white 2022

| | |
|---|---|
| Problem | `Erdos36.minimum_overlap.variants.lower.white_2022.R1.H1` — https://lefttosolve.com/p/Erdos36.minimum_overlap.variants.lower.white_2022.R1.H1 |
| Status on Left to Solve | **Step: one hypothesis of a reduction of a larger problem** |
| Result | proof of the formal statement |
| Accepted | 2026-11-27, pull request https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/12280 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 6 |

## Problem as listed

> ∀ f : ℝ → ℝ, Measurable f → (∀ t, 0 ≤ f t ∧ f t ≤ 1) →
>   (∫ t in (-1 : ℝ)..1, f t) = 1 →
>   ∃ x : ℝ, (0.379005 : ℝ) ≤
>     ∫ t in (-1 : ℝ)..1, f t * (Set.Icc (-1 : ℝ) 1).indicator (fun y => 1 - f y) (x + t)
> 
> /-- The tent interpolation of the overlap counts is at most the maximum overlap. -/

## Files

- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Step H1 of Erdős Problem 36 — white 2022. Left to Solve, problem Erdos36.minimum_overlap.variants.lower.white_2022.R1.H1. https://github.com/Volkopat/math/tree/main/results/Erdos36.minimum_overlap.variants.lower.white_2022.R1.H1 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_erdos36_minimum_overlap_variants_lower_white_2022_r1_h1,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Step H1 of Erdős Problem 36 — white 2022},
  year         = {2026},
  howpublished = {Left to Solve, problem Erdos36.minimum\_overlap.variants.lower.white\_2022.R1.H1},
  url          = {https://github.com/Volkopat/math/tree/main/results/Erdos36.minimum_overlap.variants.lower.white_2022.R1.H1},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem Erdos36.minimum\_overlap.variants.lower.white\_2022.R1.H1, pull request 12280.}
}
```
