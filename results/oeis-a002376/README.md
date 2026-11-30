# A002376: Least number of positive cubes needed to sum to n.

| | |
|---|---|
| Problem | `oeis-a002376` — https://lefttosolve.com/p/oeis-a002376 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A002376 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | disproof (the formal statement is false) |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/24922 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> The g.f. conjectured by Simon Plouffe in his 1992 dissertation,

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ((PowerSeries.X + 1) * (PowerSeries.X ^ 2 + 1) * (PowerSeries.X ^ 4 + 1) *
        (PowerSeries.X - 1) ^ 2) *
      PowerSeries.mk (fun k => (A002376 (k + 1) : ℤ)) =
      -(-1 - PowerSeries.X - PowerSeries.X ^ 2 - PowerSeries.X ^ 3 - PowerSeries.X ^ 4 -
        PowerSeries.X ^ 5 - PowerSeries.X ^ 6 + PowerSeries.C (6 : ℤ) * PowerSeries.X ^ 7)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 disproof for: A002376: Least number of positive cubes needed to sum to n.. Left to Solve, problem oeis-a002376. https://github.com/Volkopat/math/tree/main/results/oeis-a002376 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a002376,
  author       = {Patil, D.},
  title        = {Lean 4 disproof for: A002376: Least number of positive cubes needed to sum to n.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a002376},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a002376},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a002376, pull request 24922.}
}
```
