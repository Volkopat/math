# A291697: a(n) = [x^n] Product_{k>=0} ((1 + x^(2*k+1))/(1 - x^(2*k+1)))^n.

| | |
|---|---|
| Problem | `oeis-a291697` — https://lefttosolve.com/p/oeis-a291697 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A291697 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/14928 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> From Peter Bala, Apr 18 2023: The Gauss congruences a(n*p^k) == a(n*p^(k-1)) (mod p^k) hold for all primes p and all positive integers n and k. Conjecture: the supercongruence a(p) == 2*p + 2 (mod p^3) holds for all primes p >= 5. Cf. A270919.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p : ℕ, p.Prime → 5 ≤ p → ((p : ℤ) ^ 3) ∣ (a p - (2 * (p : ℤ) + 2))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A291697: a(n) = [x^n] Product_{k>=0} ((1 + x^(2*k+1))/(1 - x^(2*k+1)))^n.. Left to Solve, problem oeis-a291697. https://github.com/Volkopat/math/tree/main/results/oeis-a291697 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a291697,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A291697: a(n) = [x^n] Product\_(k>=0) ((1 + x^(2*k+1))/(1 - x^(2*k+1)))^n.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a291697},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a291697},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a291697, pull request 14928.}
}
```
