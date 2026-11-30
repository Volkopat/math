# A396805: E.g.f. satisfies A(x) = x*exp( A^5(x) ).

| | |
|---|---|
| Problem | `oeis-a396805` — https://lefttosolve.com/p/oeis-a396805 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A396805 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | disproof (the formal statement is false) |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/23582 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjecture: a(n) is odd iff n is odd for n >= 1. · Conjecture: a(n) == [0,1,0] repeating (mod 3) for n >= 3. · Conjecture: a(n) == [1,2,3,4,0] repeating (mod 5) for n >= 1.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ n : ℕ, 1 ≤ n → a n ≡ (n : ℤ) [ZMOD 5]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 disproof for: A396805: E.g.f. satisfies A(x) = x*exp( A^5(x) ).. Left to Solve, problem oeis-a396805. https://github.com/Volkopat/math/tree/main/results/oeis-a396805 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a396805,
  author       = {Patil, D.},
  title        = {Lean 4 disproof for: A396805: E.g.f. satisfies A(x) = x*exp( A^5(x) ).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a396805},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a396805},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a396805, pull request 23582.}
}
```
