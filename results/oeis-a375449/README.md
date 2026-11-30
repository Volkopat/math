# A375449: Expansion of g.f. A(x) satisfying [x^n] x*A'(x) / (1 - n*A(x)) = n^(n+1) for n >= 1.

| | |
|---|---|
| Problem | `oeis-a375449` — https://lefttosolve.com/p/oeis-a375449 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A375449 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/29976 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: for n > 1, a(n) is odd iff n is of the form 2^k-2 or 2^k-1 for some k > 1.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ A : PowerSeries ℤ, IsA375449 A →
      ∀ n : ℕ, 1 < n →
        (Odd (PowerSeries.coeff n A) ↔ ∃ k : ℕ, 1 < k ∧ (n = 2 ^ k - 2 ∨ n = 2 ^ k - 1))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Faithful: integral A with A(0)=0 and [x^n] xA'/(1-nA) = n^(n+1) for n>=1; a(n) odd iff n = 2^k-2 or 2^k-1 (k>1) for n>1. trureturing proved exactly this parity classification (module D5/S1/Recurrence/Invariants/HannaDiagonalDerivativeParity, added 2026-10-24). Known.

Evidence cited by the reviewer: https://oeis.org/A375449, https://github.com/the-omega-institute/trureturing/blob/dev/Problems/oeis-a375449-hanna-diagonal-parity.md

## How to cite

D. Patil (2026). Lean 4 proof for: A375449: Expansion of g.f. A(x) satisfying [x^n] x*A'(x) / (1 - n*A(x)) = n^(n+1) for n >= 1.. Left to Solve, problem oeis-a375449. https://github.com/Volkopat/math/tree/main/results/oeis-a375449 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a375449,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A375449: Expansion of g.f. A(x) satisfying [x^n] x*A'(x) / (1 - n*A(x)) = n^(n+1) for n >= 1.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a375449},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a375449},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a375449, pull request 29976.}
}
```
