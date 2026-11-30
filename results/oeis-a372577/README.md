# A372577: Expansion of g.f. A(x) satisfying A(x)^2 = A(A( x*A(x) + x*A(x)^2 )).

| | |
|---|---|
| Problem | `oeis-a372577` — https://lefttosolve.com/p/oeis-a372577 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A372577 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/84084 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(6*n - 3) == 3 (mod 4) and a(6*n - k) == 1 (mod 4) when k = {0,1,2,4,5} for n >= 1.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ (A : PowerSeries ℤ),
      PowerSeries.constantCoeff A = 0 →
      PowerSeries.coeff 1 A = 1 →
      A ^ 2 = compPS A (compPS A (PowerSeries.X * A + PowerSeries.X * A ^ 2)) →
      ∀ n : ℕ, 1 ≤ n →
        PowerSeries.coeff (6 * n - 3) A % 4 = 3 ∧
        PowerSeries.coeff (6 * n) A % 4 = 1 ∧
        PowerSeries.coeff (6 * n - 1) A % 4 = 1 ∧
        PowerSeries.coeff (6 * n - 2) A % 4 = 1 ∧
        PowerSeries.coeff (6 * n - 4) A % 4 = 1 ∧
        PowerSeries.coeff (6 * n - 5) A % 4 = 1
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A372577: Expansion of g.f. A(x) satisfying A(x)^2 = A(A( x*A(x) + x*A(x)^2 )).. Left to Solve, problem oeis-a372577. https://github.com/Volkopat/math/tree/main/results/oeis-a372577 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a372577,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A372577: Expansion of g.f. A(x) satisfying A(x)^2 = A(A( x*A(x) + x*A(x)^2 )).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a372577},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a372577},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a372577, pull request 84084.}
}
```
