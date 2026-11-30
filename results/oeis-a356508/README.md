# A356508: G.f. A(x) satisfies: 2 = Product_{n>=1} (1 + x^n*A(x)) * (1 + x^(n-1)/A(x)).

| | |
|---|---|
| Problem | `oeis-a356508` — https://lefttosolve.com/p/oeis-a356508 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A356508 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/28148 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjecture: a(n) == 2 (mod 4) at n = 2*k for all k > 0 that have an odd number of partitions (A052002), otherwise a(n) == 0 (mod 4) when n > 0.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ (A : PowerSeries ℤ),
    PowerSeries.constantCoeff A = 1 →
    (∀ r : ℕ, (if r = 0 then (2 : ℤ) else 0) =
      PowerSeries.coeff r
        (∏ n ∈ Finset.Icc 1 (r + 1),
          (1 + PowerSeries.X ^ n * A) * (1 + PowerSeries.X ^ (n - 1) * Ring.inverse A))) →
    (∀ k : ℕ, 0 < k →
      PowerSeries.coeff (2 * k) A % 4 =
        if Odd (Fintype.card (Nat.Partition k)) then 2 else 0) ∧
    (∀ k : ℕ, PowerSeries.coeff (2 * k + 1) A % 4 = 0)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A356508: G.f. A(x) satisfies: 2 = Product_{n>=1} (1 + x^n*A(x)) * (1 + x^(n-1)/A(x)).. Left to Solve, problem oeis-a356508. https://github.com/Volkopat/math/tree/main/results/oeis-a356508 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a356508,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A356508: G.f. A(x) satisfies: 2 = Product\_(n>=1) (1 + x^n*A(x)) * (1 + x^(n-1)/A(x)).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a356508},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a356508},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a356508, pull request 28148.}
}
```
