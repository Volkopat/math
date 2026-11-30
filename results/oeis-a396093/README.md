# A396093: G.f. A(x) = B(B(B(x))), the third iteration of B(x) = x/(1-x)^2.

| | |
|---|---|
| Problem | `oeis-a396093` — https://lefttosolve.com/p/oeis-a396093 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A396093 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/24023 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(2*n) is even for n >= 1. · Conjecture: a(2*n-1) is even iff n is of the form 5*k-2 (k >= 1) for n >= 1.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ n : ℕ, 1 ≤ n → Even (a (2 * n))) ∧
    (∀ n : ℕ, 1 ≤ n → (Even (a (2 * n - 1)) ↔ ∃ k : ℕ, 1 ≤ k ∧ n = 5 * k - 2))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a396093.pdf`](oeis-a396093.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Both of Hanna's parity conjectures for the third iterate of x/(1-x)^2 are stated faithfully: a(2n) even, and a(2n-1) even iff n=5k-2. Mod 2, B(x)=x/(1+x^2), so the iterate is a rational function over GF(2) with periodic coefficient parity. No earlier proof found in the libraries or the entry. Routine. Second review: Parity of coefficients of a rational g.f.; finite periodicity check.

Evidence cited by the reviewer: https://oeis.org/A396093, https://oeis.org/A396093

## How to cite

D. Patil (2026). Lean 4 proof for: A396093: G.f. A(x) = B(B(B(x))), the third iteration of B(x) = x/(1-x)^2.. Left to Solve, problem oeis-a396093. https://github.com/Volkopat/math/tree/main/results/oeis-a396093 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a396093,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A396093: G.f. A(x) = B(B(B(x))), the third iteration of B(x) = x/(1-x)^2.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a396093},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a396093},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a396093, pull request 24023.}
}
```
