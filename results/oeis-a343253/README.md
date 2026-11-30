# A343253: a(n) is the least k0 <= n such that v11(n), the 11-adic order of n, can be obtained by the formula: v11(n) = log11(n / L11(k0, n))

| | |
|---|---|
| Problem | `oeis-a343253` — https://lefttosolve.com/p/oeis-a343253 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A343253 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/37919 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n) is the greatest power of a prime different from 11 that divides n.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ n : ℕ, 1 ≤ n →
    let k₀ := maxOtherPrimePow 11 n
    1 ≤ k₀ ∧ k₀ ≤ n ∧
    L 11 k₀ n * 11 ^ (n.factorization 11) = n ∧
    ∀ k : ℕ, 1 ≤ k → k < k₀ → L 11 k n * 11 ^ (n.factorization 11) ≠ n
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> de Castro's conjecture is stated faithfully: the least cutoff k0 recovering v_11(n) is the largest prime power dividing n with prime other than 11, or 1 for powers of 11. Lien-Hung Su, 'Denominator Profiles and Prime-Power Thresholds in Binomial Coefficients' (Zenodo 23455399, 2026-10-19), determines the least cutoff for all five sister families A343249-A343253 (p = 2,3,5,7,11), and sketches the argument in a comment on A343249. The sisters A343251 and A343252 were already judged known on this basis.

Evidence cited by the reviewer: https://oeis.org/A343253, https://doi.org/10.5281/zenodo.23455399, https://oeis.org/A343249

## How to cite

D. Patil (2026). Lean 4 proof for: A343253: a(n) is the least k0 <= n such that v11(n), the 11-adic order of n, can be obtained by the formula: v11(n) = log11(n / L11(k0, n)). Left to Solve, problem oeis-a343253. https://github.com/Volkopat/math/tree/main/results/oeis-a343253 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a343253,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A343253: a(n) is the least k0 <= n such that v11(n), the 11-adic order of n, can be obtained by the formula: v11(n) = log11(n / L11(k0, n))},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a343253},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a343253},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a343253, pull request 37919.}
}
```
