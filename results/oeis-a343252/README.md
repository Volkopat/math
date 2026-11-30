# A343252: a(n) is the least k0 <= n such that v7(n), the 7-adic order of n, can be obtained by the formula: v7(n) = log7(n / L7(k0, n)), whe

| | |
|---|---|
| Problem | `oeis-a343252` — https://lefttosolve.com/p/oeis-a343252 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A343252 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/34674 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n) is the greatest power of a prime different from 7 that divides n.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ n : ℕ, 1 ≤ n →
    let k₀ := maxOtherPrimePow 7 n
    1 ≤ k₀ ∧ k₀ ≤ n ∧
    L 7 k₀ n * 7 ^ (n.factorization 7) = n ∧
    ∀ k : ℕ, 1 ≤ k → k < k₀ → L 7 k n * 7 ^ (n.factorization 7) ≠ n
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Lien-Hung Su, 'Denominator Profiles and Prime-Power Thresholds in Binomial Coefficients' (Zenodo 23455399, 2026-10-19) determines the least cutoff for all five families A343249-A343253 (p = 2,3,5,7,11), and Su sketches the same argument in a comment on A343249 (denominator divides gcd(n,k), Lucas at k=q^e). Statement faithful (a(n)=1 for powers of 7, matching data a(7)=1).

Evidence cited by the reviewer: https://doi.org/10.5281/zenodo.23455399, https://oeis.org/A343249, https://oeis.org/A343252

## How to cite

D. Patil (2026). Lean 4 proof for: A343252: a(n) is the least k0 <= n such that v7(n), the 7-adic order of n, can be obtained by the formula: v7(n) = log7(n / L7(k0, n)), whe. Left to Solve, problem oeis-a343252. https://github.com/Volkopat/math/tree/main/results/oeis-a343252 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a343252,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A343252: a(n) is the least k0 <= n such that v7(n), the 7-adic order of n, can be obtained by the formula: v7(n) = log7(n / L7(k0, n)), whe},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a343252},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a343252},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a343252, pull request 34674.}
}
```
