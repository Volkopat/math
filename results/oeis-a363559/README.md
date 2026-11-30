# A363559: Expansion of g.f. A(x) = Sum_{n=-oo..+oo} x^n * (3 + x^n)^(2*n).

| | |
|---|---|
| Problem | `oeis-a363559` — https://lefttosolve.com/p/oeis-a363559 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A363559 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26643 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> a(2^n) = 9^(2^n) for n > 0 (conjecture). · a(p) = p*3^(p-1) + 9^p for primes p > 3 (conjecture).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ m : ℕ, 0 < m → PowerSeries.coeff (2 ^ m) A = (9 : ℤ) ^ (2 ^ m)) ∧
    (∀ p : ℕ, Nat.Prime p → 3 < p → PowerSeries.coeff p A = (p : ℤ) * (3 : ℤ) ^ (p - 1) + (9 : ℤ) ^ p)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A363559: Expansion of g.f. A(x) = Sum_{n=-oo..+oo} x^n * (3 + x^n)^(2*n).. Left to Solve, problem oeis-a363559. https://github.com/Volkopat/math/tree/main/results/oeis-a363559 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a363559,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A363559: Expansion of g.f. A(x) = Sum\_(n=-oo..+oo) x^n * (3 + x^n)^(2*n).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a363559},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a363559},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a363559, pull request 26643.}
}
```
