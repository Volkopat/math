# Ben Green's Open Problem 70 — empty pentagon

| | |
|---|---|
| Problem | `Green70.green_70.variants.empty_pentagon` — https://lefttosolve.com/p/Green70.green_70.variants.empty_pentagon |
| Source | Green's 100 Open Problems — https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.70 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-27, pull request https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/5204 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 17 |

## Problem as listed

> Generalised empty pentagon theorem [ABBCDHKLPW11, Theorem 3]: for every integer $k \geq 2$,
> every sufficiently large finite set of points in the plane contains $k$ collinear points or an
> empty pentagon. By `HasEmptyPentagon.hasMutuallyVisible`, this implies
> `green_70.variants.five_visible`, which is [ABBCDHKLPW11, Theorem 5].

## Formal statement (Lean 4)

```lean
theorem green_70.variants.empty_pentagon :
    ∀ k : ℕ, 2 ≤ k → ∃ n₀ : ℕ, ∀ P : Finset (ℝ × ℝ),
      n₀ ≤ #P → HasCollinear k P ∨ HasEmptyPentagon P
```

## Files

- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Ben Green's Open Problem 70 — empty pentagon. Left to Solve, problem Green70.green_70.variants.empty_pentagon. https://github.com/Volkopat/math/tree/main/results/Green70.green_70.variants.empty_pentagon . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_green70_green_70_variants_empty_pentagon,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Ben Green's Open Problem 70 — empty pentagon},
  year         = {2026},
  howpublished = {Left to Solve, problem Green70.green\_70.variants.empty\_pentagon},
  url          = {https://github.com/Volkopat/math/tree/main/results/Green70.green_70.variants.empty_pentagon},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem Green70.green\_70.variants.empty\_pentagon, pull request 5204.}
}
```
