# A230961: Boustrophedon transform of factorials beginning with 1, cf. A000142.

| | |
|---|---|
| Problem | `oeis-a230961` — https://lefttosolve.com/p/oeis-a230961 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A230961 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/44739 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> E.g.f.: conjecture: (tan(x)+sec(x))/(1-2*x+x^2) = (1- 12*x/ (Q(0)+6*x+3*x^2))/(1-x)^2, where Q(k) = 2*(4*k+1)*(32*k^2+16*k - x^2-6) - x^4*(4*k-1)*(4*k+7)/Q(k+1) ; (continued fraction).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ (Q : ℕ → PowerSeries ℚ) (E : PowerSeries ℚ),
      IsCF230961 Q →
      (1 - PowerSeries.X) ^ 2 * cosPS * E = 1 + sinPS →
      (1 - PowerSeries.X) ^ 2 *
        (Q 0 + PowerSeries.C 6 * PowerSeries.X + PowerSeries.C 3 * PowerSeries.X ^ 2) * E =
        Q 0 + PowerSeries.C 6 * PowerSeries.X + PowerSeries.C 3 * PowerSeries.X ^ 2 -
          PowerSeries.C 12 * PowerSeries.X
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A230961: Boustrophedon transform of factorials beginning with 1, cf. A000142.. Left to Solve, problem oeis-a230961. https://github.com/Volkopat/math/tree/main/results/oeis-a230961 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a230961,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A230961: Boustrophedon transform of factorials beginning with 1, cf. A000142.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a230961},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a230961},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a230961, pull request 44739.}
}
```
