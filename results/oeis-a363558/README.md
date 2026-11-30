# A363558: Expansion of g.f. A(x) = Sum_{n=-oo..+oo} x^n * (2 + x^n)^(2*n).

| | |
|---|---|
| Problem | `oeis-a363558` — https://lefttosolve.com/p/oeis-a363558 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A363558 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26606 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> a(2^n) = 4^(2^n) for n > 0 (conjecture). · a(p) = p*2^(p-1) + 4^p for primes p > 3 (conjecture).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ m : ℕ, 0 < m → PowerSeries.coeff (2 ^ m) A = (4 : ℤ) ^ (2 ^ m)) ∧
    (∀ p : ℕ, Nat.Prime p → 3 < p → PowerSeries.coeff p A = (p : ℤ) * (2 : ℤ) ^ (p - 1) + (4 : ℤ) ^ p)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A363558: Expansion of g.f. A(x) = Sum_{n=-oo..+oo} x^n * (2 + x^n)^(2*n).. Left to Solve, problem oeis-a363558. https://github.com/Volkopat/math/tree/main/results/oeis-a363558 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a363558,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A363558: Expansion of g.f. A(x) = Sum\_(n=-oo..+oo) x^n * (2 + x^n)^(2*n).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a363558},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a363558},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a363558, pull request 26606.}
}
```
