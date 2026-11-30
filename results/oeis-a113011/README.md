# A113011: Decimal expansion of 1/(sqrt(e) - 1).

| | |
|---|---|
| Problem | `oeis-a113011` — https://lefttosolve.com/p/oeis-a113011 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A113011 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/83636 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: 1/(sqrt(e) - 1) = 1 + K_{n>=1} 2*n/(4*n^2-1)/1, where K is the Gauss notation for an infinite continued fraction. In the expanded form, 1/(sqrt(e) - 1) = 1 + 2/3/(1 + 4/15/(1 + 6/35/(1 + ...))) (see Beit-Halachmi and Kaminer).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    Filter.Tendsto cfConv Filter.atTop (nhds (1 / (Real.sqrt (Real.exp 1) - 1)))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A113011: Decimal expansion of 1/(sqrt(e) - 1).. Left to Solve, problem oeis-a113011. https://github.com/Volkopat/math/tree/main/results/oeis-a113011 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a113011,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A113011: Decimal expansion of 1/(sqrt(e) - 1).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a113011},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a113011},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a113011, pull request 83636.}
}
```
