# A184145: 1/4 the number of (n+1) X 2 0..3 arrays with every 2 X 2 subblock having at least two equal elements connected horizontally or ver

| | |
|---|---|
| Problem | `oeis-a184145` — https://lefttosolve.com/p/oeis-a184145 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A184145 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/27895 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Apr 12 2018: G.f.: x*(43 + 112*x) / (1 - 9*x - 28*x^2). a(n) = (2^(-n)*((9-sqrt(193))^n*(-25+2*sqrt(193)) + (9+sqrt(193))^n*(25+2*sqrt(193)))) / sqrt(193).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - 9 * PowerSeries.X - 28 * PowerSeries.X ^ 2) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A184145 n : ℤ)) =
      PowerSeries.X * (43 + 112 * PowerSeries.X) ∧
    (∀ n : ℕ, 1 ≤ n →
      (A184145 n : ℝ) =
        ((2 : ℝ) ^ (-(n : ℤ)) *
          ((9 - Real.sqrt 193) ^ n * (-25 + 2 * Real.sqrt 193) +
           (9 + Real.sqrt 193) ^ n * (25 + 2 * Real.sqrt 193))) / Real.sqrt 193)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a184145.pdf`](oeis-a184145.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Faithful Hardin array count (1/4 of (n+1)x2 arrays over 0..3 with each 2x2 block having a horizontally/vertically adjacent equal pair); Barker's g.f. and Binet form are stated. Transfer-matrix proof of a(n)=9a(n-1)+28a(n-2); checked by transfer computation to n=29. Not in the parent table A184153, the isitsolved Hardin papers, or the searched libraries. Second review: Faithful; transfer-matrix routine.

Evidence cited by the reviewer: https://oeis.org/A184145, https://oeis.org/A184153, https://oeis.org/A184145, https://oeis.org/A184153

## How to cite

D. Patil (2026). Lean 4 proof for: A184145: 1/4 the number of (n+1) X 2 0..3 arrays with every 2 X 2 subblock having at least two equal elements connected horizontally or ver. Left to Solve, problem oeis-a184145. https://github.com/Volkopat/math/tree/main/results/oeis-a184145 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a184145,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A184145: 1/4 the number of (n+1) X 2 0..3 arrays with every 2 X 2 subblock having at least two equal elements connected horizontally or ver},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a184145},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a184145},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a184145, pull request 27895.}
}
```
