# A005103: Minimal determinant of n-dimensional norm 3 lattice.

| | |
|---|---|
| Problem | `oeis-a005103` — https://lefttosolve.com/p/oeis-a005103 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A005103 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | disproof (the formal statement is false) |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/83524 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 62 |

## Problem as listed

> The g.f. (1 + z + 2*z^2 + 2*z^3 + 6*z^4)/(1 - 2*z + 2*z*^3) conjectured by Simon Plouffe in his 1992 dissertation is almost certainly wrong.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ((1 : PowerSeries ℤ) - 2 * PowerSeries.X + 2 * PowerSeries.X ^ 3) *
      PowerSeries.mk (fun n => (a005103 n : ℤ)) =
      1 + PowerSeries.X + 2 * PowerSeries.X ^ 2 + 2 * PowerSeries.X ^ 3 + 6 * PowerSeries.X ^ 4
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 disproof for: A005103: Minimal determinant of n-dimensional norm 3 lattice.. Left to Solve, problem oeis-a005103. https://github.com/Volkopat/math/tree/main/results/oeis-a005103 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a005103,
  author       = {Patil, D.},
  title        = {Lean 4 disproof for: A005103: Minimal determinant of n-dimensional norm 3 lattice.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a005103},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a005103},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a005103, pull request 83524.}
}
```
