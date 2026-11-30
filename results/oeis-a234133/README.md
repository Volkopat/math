# A234133: Number of (n+1) X (1+1) 0..3 arrays with every 2 X 2 subblock having the sum of the absolute values of all six edge and diagonal d

| | |
|---|---|
| Problem | `oeis-a234133` — https://lefttosolve.com/p/oeis-a234133 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A234133 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/28557 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Oct 13 2018: G.f.: 16*x*(2 + x - 14*x^2) / ((1 - 2*x)*(1 - 8*x^2)). a(n) = 2^(3+n) + 2^(-1/2+(3*n)/2)*(4-4*(-1)^n + 3*sqrt(2) + 3*(-1)^n*sqrt(2)).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - 2 * PowerSeries.X) * (1 - 8 * PowerSeries.X ^ 2) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A234133 n : ℤ)) =
      16 * PowerSeries.X * (2 + PowerSeries.X - 14 * PowerSeries.X ^ 2) ∧
    (∀ n : ℕ, 1 ≤ n →
      (A234133 n : ℝ) =
        (2 : ℝ) ^ (3 + n) +
        (2 : ℝ) ^ (-(1 : ℝ) / 2 + (3 * (n : ℝ)) / 2) *
          (4 - 4 * (-1 : ℝ) ^ n + 3 * Real.sqrt 2 + 3 * (-1 : ℝ) ^ n * Real.sqrt 2))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a234133.pdf`](oeis-a234133.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Barker's g.f. and closed form for Hardin's (n+1)x2 0..3 arrays with each 2x2 block's six differences summing to 9. The definition reproduces the data (brute force n=1..5). No earlier proof found (parent A234140, isitsolved, Zenodo). Routine transfer matrix. Second review: Faithful; a routine two-column transfer-matrix proof of Barker's conjectures. No prior proof found.

Evidence cited by the reviewer: https://oeis.org/A234133, https://oeis.org/A234140, https://oeis.org/A234133, https://oeis.org/A234140

## How to cite

D. Patil (2026). Lean 4 proof for: A234133: Number of (n+1) X (1+1) 0..3 arrays with every 2 X 2 subblock having the sum of the absolute values of all six edge and diagonal d. Left to Solve, problem oeis-a234133. https://github.com/Volkopat/math/tree/main/results/oeis-a234133 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a234133,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A234133: Number of (n+1) X (1+1) 0..3 arrays with every 2 X 2 subblock having the sum of the absolute values of all six edge and diagonal d},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a234133},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a234133},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a234133, pull request 28557.}
}
```
