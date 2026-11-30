# A272468: E.g.f.: ( (sin(2*x) + sin(3*x)) / sin(5*x) )^(1/6).

| | |
|---|---|
| Problem | `oeis-a272468` — https://lefttosolve.com/p/oeis-a272468 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A272468 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/45911 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: Given positive integers a and b, then the coefficient of x^(2*n)/(2*n)! is integral for n>=0 in the power series expansion of ( (sin(a*x) + sin(b*x)) / sin((a+b)*x) )^(1/(a*b)).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ (a b : ℕ), 0 < a → 0 < b →
      ∀ (F : PowerSeries ℚ),
        PowerSeries.coeff 0 F = 1 →
        F ^ (a * b) * PowerSeries.rescale ((a + b : ℕ) : ℚ) sinPS =
          PowerSeries.rescale (a : ℚ) sinPS + PowerSeries.rescale (b : ℚ) sinPS →
        ∀ n : ℕ, ∃ z : ℤ,
          ((Nat.factorial (2 * n) : ℕ) : ℚ) * PowerSeries.coeff (2 * n) F = (z : ℚ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A272468: E.g.f.: ( (sin(2*x) + sin(3*x)) / sin(5*x) )^(1/6).. Left to Solve, problem oeis-a272468. https://github.com/Volkopat/math/tree/main/results/oeis-a272468 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a272468,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A272468: E.g.f.: ( (sin(2*x) + sin(3*x)) / sin(5*x) )^(1/6).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a272468},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a272468},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a272468, pull request 45911.}
}
```
