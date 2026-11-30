# A227121: Number of n X 2 0,1 arrays indicating 2 X 2 subblocks of some larger (n+1) X 3 binary array having a sum of zero, with rows and co

| | |
|---|---|
| Problem | `oeis-a227121` — https://lefttosolve.com/p/oeis-a227121 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A227121 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/36665 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Sep 07 2018: G.f.: x*(3 - 8*x + 8*x^2 - 2*x^3) / (1 - x)^5. a(n) = 5*a(n-1) - 10*a(n-2) + 10*a(n-3) - 5*a(n-4) + a(n-5) for n>5.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (PowerSeries.mk fun n => (a n : ℚ)) * (1 - PowerSeries.X) ^ 5 =
      PowerSeries.X * (3 - 8 * PowerSeries.X + 8 * PowerSeries.X ^ 2 - 2 * PowerSeries.X ^ 3) ∧
    ∀ n : ℕ, 5 < n → (a n : ℤ) = 5 * (a (n - 1) : ℤ) - 10 * (a (n - 2) : ℤ) + 10 * (a (n - 3) : ℤ) - 5 * (a (n - 4) : ℤ) + (a (n - 5) : ℤ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a227121.pdf`](oeis-a227121.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> The same family (sum-zero indicator). The g.f. matches all 41 terms. No prior proof was found. Routine. Second review: Hardin/Barker empirical formulas stated faithfully; my independent enumeration matches the data and the formulas hold on the full b-file. Transfer-matrix style proof of a rational g.f.; routine.

Evidence cited by the reviewer: https://oeis.org/A227121, https://oeis.org/A227121, https://oeis.org/A227125

## How to cite

D. Patil (2026). Lean 4 proof for: A227121: Number of n X 2 0,1 arrays indicating 2 X 2 subblocks of some larger (n+1) X 3 binary array having a sum of zero, with rows and co. Left to Solve, problem oeis-a227121. https://github.com/Volkopat/math/tree/main/results/oeis-a227121 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a227121,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A227121: Number of n X 2 0,1 arrays indicating 2 X 2 subblocks of some larger (n+1) X 3 binary array having a sum of zero, with rows and co},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a227121},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a227121},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a227121, pull request 36665.}
}
```
