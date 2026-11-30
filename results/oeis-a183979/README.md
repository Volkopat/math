# A183979: 1/4 the number of (n+1) X 3 binary arrays with all 2 X 2 subblock sums the same.

| | |
|---|---|
| Problem | `oeis-a183979` — https://lefttosolve.com/p/oeis-a183979 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A183979 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/28678 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjectures from Colin Barker, Apr 07 2018: G.f.: x*(6 - 10*x - 13*x^2 + 20*x^3) / ((1 - x)*(1 - 2*x)*(1 - 2*x^2)). a(n) = (3*2^(n/2) + 2^n + 6) / 2 for n even. a(n) = 2^(n-1) + 2^((n+1)/2) + 3 for n odd.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - PowerSeries.X) * (1 - 2 * PowerSeries.X) * (1 - 2 * PowerSeries.X ^ 2) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A183979 n : ℤ)) =
      PowerSeries.X * (6 - 10 * PowerSeries.X - 13 * PowerSeries.X ^ 2 + 20 * PowerSeries.X ^ 3) ∧
    (∀ n : ℕ, 1 ≤ n →
      if Even n then 2 * A183979 n = 3 * 2 ^ (n / 2) + 2 ^ n + 6
      else A183979 n = 2 ^ (n - 1) + 2 ^ ((n + 1) / 2) + 3)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A183979: 1/4 the number of (n+1) X 3 binary arrays with all 2 X 2 subblock sums the same.. Left to Solve, problem oeis-a183979. https://github.com/Volkopat/math/tree/main/results/oeis-a183979 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a183979,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A183979: 1/4 the number of (n+1) X 3 binary arrays with all 2 X 2 subblock sums the same.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a183979},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a183979},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a183979, pull request 28678.}
}
```
