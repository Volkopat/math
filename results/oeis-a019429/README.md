# A019429: Continued fraction for tan(1/6).

| | |
|---|---|
| Problem | `oeis-a019429` — https://lefttosolve.com/p/oeis-a019429 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A019429 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/83038 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjecture: a(n) = (-1+3*(-1)^n-6*(-1+(-1)^n)*n)/2 for n>1. a(n) = 2*a(n-2)-a(n-4) for n>5. G.f.: x*(x^4-x^3+6*x^2+x+5) / ((x-1)^2*(x+1)^2). · From Peter Bala, Nov 18 2019: a(2*n) = 1 and a(2*n+1) = 12*n + 4, both for n >= 1. The above conjectures are correct. The simple continued fraction expansion for tan(1/6) may be derived by setting z = 1/6 in Lambert's continued fraction tan(z) = z/(1 - z^2/(3 - z^2/(5 - ... ))) and then, after using an equivalence transformation, making repeated use of the identity 1/(n - 1/m) = 1/((n - 1) + 1/(1 + 1/(m - 1))). A similar approach produces the related simple continued fraction expansions 2*tan(1/6) = [0, 2, 1, 34, 1, 13, 1, 82, 1, 25, 1, 130, 1, 37, 1, 178, 1, 49, ...], with denominators c(2*n) = 1, c(4*n+1) = 12*n + 1, both for n >= 1, and c(4*n+3) = 48*n + 34 for n >= 0; 3*tan(1/6) = [0; 1, 1, 52, 1, 8, 1, 124, 1, 16, 1, 196, 1, 24, 1, 268, 1, 32

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    cfCoeff (Real.tan (1 / 6)) 0 = 0 ∧
    cfCoeff (Real.tan (1 / 6)) 1 = 5 ∧
    (∀ n : ℕ, 1 ≤ n → cfCoeff (Real.tan (1 / 6)) (2 * n) = 1) ∧
    (∀ n : ℕ, 1 ≤ n → cfCoeff (Real.tan (1 / 6)) (2 * n + 1) = 12 * (n : ℤ) + 4) ∧
    (∀ n : ℕ, 2 ≤ n →
      2 * cfCoeff (Real.tan (1 / 6)) n =
        -1 + 3 * (-1 : ℤ) ^ n - 6 * (-1 + (-1 : ℤ) ^ n) * (n : ℤ)) ∧
    (∀ n : ℕ, 6 ≤ n →
      cfCoeff (Real.tan (1 / 6)) n =
        2 * cfCoeff (Real.tan (1 / 6)) (n - 2) - cfCoeff (Real.tan (1 / 6)) (n - 4))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-12-01)

> Night review: Not open: the OEIS entry A019429 itself records the resolution: 'The above conjectures are correct' via Lambert's continued fraction for tan; 446-line proof.

Evidence cited by the reviewer: https://oeis.org/A019429

## How to cite

D. Patil (2026). Lean 4 proof for: A019429: Continued fraction for tan(1/6).. Left to Solve, problem oeis-a019429. https://github.com/Volkopat/math/tree/main/results/oeis-a019429 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a019429,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A019429: Continued fraction for tan(1/6).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a019429},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a019429},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a019429, pull request 83038.}
}
```
