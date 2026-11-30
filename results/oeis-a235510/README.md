# A235510: Number of (n+1) X (1+1) 0..1 arrays with the sum of each 2 X 2 subblock maximum and minimum lexicographically nondecreasing rowwis

| | |
|---|---|
| Problem | `oeis-a235510` — https://lefttosolve.com/p/oeis-a235510 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A235510 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31389 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Mar 19 2018: G.f.: x*(16 - 6*x - 23*x^2 + 6*x^3 + 8*x^4) / ((1 - x)^2*(1 + x)*(1 - 3*x - 2*x^2)). a(n) = (1/544)*(-221 - 68*(-1)^n + 2^(-1-n)*((2533-611*sqrt(17))*(3-sqrt(17))^n + (3+sqrt(17))^n*(2533+611*sqrt(17))) - 68*(1+n)).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - PowerSeries.X) ^ 2 * (1 + PowerSeries.X) * (1 - 3 * PowerSeries.X - 2 * PowerSeries.X ^ 2) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A235510 n : ℤ)) =
      PowerSeries.X * (16 - 6 * PowerSeries.X - 23 * PowerSeries.X ^ 2 +
        6 * PowerSeries.X ^ 3 + 8 * PowerSeries.X ^ 4) ∧
    (∀ n : ℕ, 1 ≤ n →
      (A235510 n : ℝ) =
        (1 / 544 : ℝ) *
          (-221 - 68 * (-1 : ℝ) ^ n +
           (2 : ℝ) ^ (-1 - (n : ℤ)) *
             ((2533 - 611 * Real.sqrt 17) * (3 - Real.sqrt 17) ^ n +
              (3 + Real.sqrt 17) ^ n * (2533 + 611 * Real.sqrt 17)) -
           68 * (1 + (n : ℝ))))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a235510.pdf`](oeis-a235510.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Barker's g.f. and closed form for (n+1) X 2 binary arrays with max+min of consecutive 2X2 blocks nondecreasing downwards are stated faithfully; my transfer-matrix count reproduces 16, 58, 209, 746, ... The closed form is the partial-fraction expansion of the g.f. Parent A235517 has only empirical column recurrences. Routine. Second review: Faithful and true. A transfer-matrix count with an explicit rational g.f.: routine.

Evidence cited by the reviewer: https://oeis.org/A235510, https://oeis.org/A235517, https://oeis.org/A235510, https://oeis.org/A235517

## How to cite

D. Patil (2026). Lean 4 proof for: A235510: Number of (n+1) X (1+1) 0..1 arrays with the sum of each 2 X 2 subblock maximum and minimum lexicographically nondecreasing rowwis. Left to Solve, problem oeis-a235510. https://github.com/Volkopat/math/tree/main/results/oeis-a235510 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a235510,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A235510: Number of (n+1) X (1+1) 0..1 arrays with the sum of each 2 X 2 subblock maximum and minimum lexicographically nondecreasing rowwis},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a235510},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a235510},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a235510, pull request 31389.}
}
```
