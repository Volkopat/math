# A226866: Number of n X 2 (-1,0,1) arrays of determinants of 2 X 2 subblocks of some (n+1) X 3 binary array with rows and columns of the lat

| | |
|---|---|
| Problem | `oeis-a226866` — https://lefttosolve.com/p/oeis-a226866 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A226866 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/36549 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Sep 06 2018: G.f.: x*(4 - 11*x + 19*x^2 - 16*x^3 + 8*x^4 - x^5) / (1 - x)^6. a(n) = 6*a(n-1) - 15*a(n-2) + 20*a(n-3) - 15*a(n-4) + 6*a(n-5) - a(n-6) for n>6.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (PowerSeries.mk fun n => (a n : ℚ)) * (1 - PowerSeries.X) ^ 6 =
      PowerSeries.X * (4 - 11 * PowerSeries.X + 19 * PowerSeries.X ^ 2 - 16 * PowerSeries.X ^ 3 + 8 * PowerSeries.X ^ 4 - PowerSeries.X ^ 5) ∧
    ∀ n : ℕ, 6 < n → (a n : ℤ) = 6 * (a (n - 1) : ℤ) - 15 * (a (n - 2) : ℤ) + 20 * (a (n - 3) : ℤ) - 15 * (a (n - 4) : ℤ) + 6 * (a (n - 5) : ℤ) - (a (n - 6) : ℤ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A226866: Number of n X 2 (-1,0,1) arrays of determinants of 2 X 2 subblocks of some (n+1) X 3 binary array with rows and columns of the lat. Left to Solve, problem oeis-a226866. https://github.com/Volkopat/math/tree/main/results/oeis-a226866 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a226866,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A226866: Number of n X 2 (-1,0,1) arrays of determinants of 2 X 2 subblocks of some (n+1) X 3 binary array with rows and columns of the lat},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a226866},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a226866},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a226866, pull request 36549.}
}
```
