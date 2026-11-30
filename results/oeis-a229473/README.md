# A229473: Number of defective 4-colorings of an n X 2 0..3 array connected horizontally, antidiagonally and vertically with exactly one mist

| | |
|---|---|
| Problem | `oeis-a229473` — https://lefttosolve.com/p/oeis-a229473 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A229473 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/37644 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Sep 17 2018: G.f.: x*(1 - 2*x + 10*x^2 + 8*x^3) / (1 - 4*x)^2. a(n) = 2^(2*n-5) * (10*n-9) for n>2.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (PowerSeries.mk fun n => (a n : ℚ)) * (1 - 4 * PowerSeries.X) ^ 2 = PowerSeries.X * (1 - 2 * PowerSeries.X + 10 * PowerSeries.X ^ 2 + 8 * PowerSeries.X ^ 3) ∧
    ∀ n : ℕ, 2 < n → (a n : ℤ) = 2 ^ (2 * n - 5) * (10 * (n : ℤ) - 9)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a229473.pdf`](oeis-a229473.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Barker's g.f. x(1-2x+10x^2+8x^3)/(1-4x)^2 and closed form 2^(2n-5)(10n-9) (n>2) are stated faithfully for Hardin's n X 2 4-colorings with exactly one mistake (horizontal, vertical and antidiagonal adjacency, row-major color introduction). It is a routine transfer-matrix result. No prior proof was found. Second review: Barker's g.f. and closed form for Hardin's defective-colouring column (n X 2, 4 colours, H+antidiagonal+V, one mistake) are faithfully stated and proved by a transfer-matrix/DP argument. No earlier proof found. Routine.

Evidence cited by the reviewer: https://oeis.org/A229473, https://oeis.org/A229473, https://oeis.org/A229479

## How to cite

D. Patil (2026). Lean 4 proof for: A229473: Number of defective 4-colorings of an n X 2 0..3 array connected horizontally, antidiagonally and vertically with exactly one mist. Left to Solve, problem oeis-a229473. https://github.com/Volkopat/math/tree/main/results/oeis-a229473 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a229473,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A229473: Number of defective 4-colorings of an n X 2 0..3 array connected horizontally, antidiagonally and vertically with exactly one mist},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a229473},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a229473},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a229473, pull request 37644.}
}
```
