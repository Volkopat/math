# A251276: Number of (n+1) X (1+1) 0..3 arrays with no 2 X 2 subblock having its maximum diagonal element less than its minimum antidiagonal

| | |
|---|---|
| Problem | `oeis-a251276` — https://lefttosolve.com/p/oeis-a251276 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A251276 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/28545 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Nov 27 2018: G.f.: 2*x*(115 - 208*x) / (1 - 16*x + 26*x^2). a(n) = ((8-sqrt(38))^n*(-51+8*sqrt(38)) + (8+sqrt(38))^n*(51+8*sqrt(38))) / sqrt(38).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - 16 * PowerSeries.X + 26 * PowerSeries.X ^ 2) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A251276 n : ℤ)) =
      2 * PowerSeries.X * (115 - 208 * PowerSeries.X) ∧
    (∀ n : ℕ, 1 ≤ n →
      (A251276 n : ℝ) =
        ((8 - Real.sqrt 38) ^ n * (-51 + 8 * Real.sqrt 38) +
         (8 + Real.sqrt 38) ^ n * (51 + 8 * Real.sqrt 38)) / Real.sqrt 38)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a251276.pdf`](oeis-a251276.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Barker's g.f. and sqrt(38) Binet form for the 'not max diagonal < min antidiagonal' 0..3 two-column count. The definition reproduces the data. No earlier proof found. Routine. Second review: Faithful; a routine two-column transfer-matrix proof of Barker's conjectures. No prior proof found.

Evidence cited by the reviewer: https://oeis.org/A251276, https://oeis.org/A251283, https://oeis.org/A251276, https://oeis.org/A251283

## How to cite

D. Patil (2026). Lean 4 proof for: A251276: Number of (n+1) X (1+1) 0..3 arrays with no 2 X 2 subblock having its maximum diagonal element less than its minimum antidiagonal. Left to Solve, problem oeis-a251276. https://github.com/Volkopat/math/tree/main/results/oeis-a251276 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a251276,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A251276: Number of (n+1) X (1+1) 0..3 arrays with no 2 X 2 subblock having its maximum diagonal element less than its minimum antidiagonal},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a251276},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a251276},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a251276, pull request 28545.}
}
```
