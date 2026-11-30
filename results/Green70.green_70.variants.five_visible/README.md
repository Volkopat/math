# Ben Green's Open Problem 70 — five visible

| | |
|---|---|
| Problem | `Green70.green_70.variants.five_visible` — https://lefttosolve.com/p/Green70.green_70.variants.five_visible |
| Source | Green's 100 Open Problems — https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#problem.70 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-27, pull request https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/5211 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 17 |

## Problem as listed

> The answer to `green_70` is yes for $\ell \leq 5$ [Gr24]: for every $k$, every sufficiently large
> planar set contains $k$ collinear points or $5$ mutually visible points. The case $\ell = 5$ is
> [ABBCDHKLPW11, Theorem 5], and it implies the cases $\ell \leq 4$ (see
> `HasMutuallyVisible.mono`). According to [ABBCDHKLPW11, Section 1.4], the case $\ell = 4$ was
> proved in [KPW05]. In [ABBCDHKLPW11] and [PoWo10] the letters $k$ and $\ell$ are interchanged.

## Formal statement (Lean 4)

```lean
theorem green_70.variants.five_visible :
    ∀ k : ℕ, ∃ n₀ : ℕ, ∀ P : Finset (ℝ × ℝ),
      n₀ ≤ #P → HasCollinear k P ∨ HasMutuallyVisible 5 P
```

## Files

- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Ben Green's Open Problem 70 — five visible. Left to Solve, problem Green70.green_70.variants.five_visible. https://github.com/Volkopat/math/tree/main/results/Green70.green_70.variants.five_visible . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_green70_green_70_variants_five_visible,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Ben Green's Open Problem 70 — five visible},
  year         = {2026},
  howpublished = {Left to Solve, problem Green70.green\_70.variants.five\_visible},
  url          = {https://github.com/Volkopat/math/tree/main/results/Green70.green_70.variants.five_visible},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem Green70.green\_70.variants.five\_visible, pull request 5211.}
}
```
