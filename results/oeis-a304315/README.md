# A304315: Logarithmic derivative of F(x) that satisfies: [x^n] exp( n^5 * x ) / F(x) = 0 for n>0.

| | |
|---|---|
| Problem | `oeis-a304315` — https://lefttosolve.com/p/oeis-a304315 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A304315 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/42451 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n) is the number of connected n-state finite automata with 5 inputs.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ F invF : PowerSeries ℚ,
      F * invF = 1 →
      PowerSeries.coeff 0 F = 1 →
      (∀ n : ℕ, 1 ≤ n →
        PowerSeries.coeff n (PowerSeries.rescale ((n ^ 5 : ℕ) : ℚ) (PowerSeries.exp ℚ) * invF) = 0) →
      ∀ n : ℕ, 1 ≤ n →
        PowerSeries.coeff (n - 1) (PowerSeries.derivative ℚ F * invF) =
          (numLabeledSC 5 n : ℚ) / ((Nat.factorial (n - 1) : ℕ) : ℚ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A304315: Logarithmic derivative of F(x) that satisfies: [x^n] exp( n^5 * x ) / F(x) = 0 for n>0.. Left to Solve, problem oeis-a304315. https://github.com/Volkopat/math/tree/main/results/oeis-a304315 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a304315,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A304315: Logarithmic derivative of F(x) that satisfies: [x^n] exp( n^5 * x ) / F(x) = 0 for n>0.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a304315},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a304315},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a304315, pull request 42451.}
}
```
