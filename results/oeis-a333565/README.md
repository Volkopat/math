# A333565: O.g.f.: (1 + 4*x)/((1 + x)*sqrt(1 - 8*x)).

| | |
|---|---|
| Problem | `oeis-a333565` — https://lefttosolve.com/p/oeis-a333565 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A333565 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31508 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> We conjecture that this sequence satisfies the stronger congruences a(n*p^k) == a(n*p^(k-1)) ( mod p^(3*k) ) for prime p >= 3 and positive integers n and k. The particular case when n = k = 1 follows from the corresponding result for A333564. Some examples of these congruences are given below.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p : ℕ, p.Prime → 3 ≤ p → ∀ n k : ℕ, 1 ≤ n → 1 ≤ k →
    ((p : ℤ) ^ (3 * k)) ∣ (a (n * p ^ k) - a (n * p ^ (k - 1)))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A333565: O.g.f.: (1 + 4*x)/((1 + x)*sqrt(1 - 8*x)).. Left to Solve, problem oeis-a333565. https://github.com/Volkopat/math/tree/main/results/oeis-a333565 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a333565,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A333565: O.g.f.: (1 + 4*x)/((1 + x)*sqrt(1 - 8*x)).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a333565},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a333565},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a333565, pull request 31508.}
}
```
