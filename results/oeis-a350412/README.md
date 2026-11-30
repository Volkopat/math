# A350412: G.f. A(x) = Sum{n>=1} a(n)*x^n satisfies: 0 = [x^n] Sum{m=0..2*n} (A(x) - 1)^(m^2) / m!, for n > 1, with A(0) = 0.

| | |
|---|---|
| Problem | `oeis-a350412` — https://lefttosolve.com/p/oeis-a350412 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A350412 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/41987 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> This sequence is conjectured to consist entirely of integers.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ A : PowerSeries ℚ,
      PowerSeries.coeff 0 A = 0 →
      PowerSeries.coeff 1 A = 1 →
      (∀ n : ℕ, 2 ≤ n →
        PowerSeries.coeff n (∑ m ∈ Finset.range (2 * n + 1),
          PowerSeries.C ((1 : ℚ) / ((Nat.factorial m : ℕ) : ℚ)) * (A - 1) ^ (m ^ 2)) = 0) →
      ∀ n : ℕ, ∃ z : ℤ, PowerSeries.coeff n A = (z : ℚ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A350412: G.f. A(x) = Sum{n>=1} a(n)*x^n satisfies: 0 = [x^n] Sum{m=0..2*n} (A(x) - 1)^(m^2) / m!, for n > 1, with A(0) = 0.. Left to Solve, problem oeis-a350412. https://github.com/Volkopat/math/tree/main/results/oeis-a350412 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a350412,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A350412: G.f. A(x) = Sum(n>=1) a(n)*x^n satisfies: 0 = [x^n] Sum(m=0..2*n) (A(x) - 1)^(m^2) / m!, for n > 1, with A(0) = 0.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a350412},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a350412},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a350412, pull request 41987.}
}
```
