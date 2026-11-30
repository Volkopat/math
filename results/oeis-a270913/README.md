# A270913: Coefficient of x^n in Product_{k>=1} (1+x^k)^n.

| | |
|---|---|
| Problem | `oeis-a270913` — https://lefttosolve.com/p/oeis-a270913 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A270913 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/14671 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> From Peter Bala, Apr 18 2023: The Gauss congruences a(n*p^k) == a(n*p^(k-1)) (mod p^k) hold for all primes p and all positive integers n and k. Conjecture: the supercongruence a(p) == p + 1 (mod p^2) holds for all primes p.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p : ℕ, p.Prime → ((p : ℤ) ^ 2) ∣ (a p - ((p : ℤ) + 1))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A270913: Coefficient of x^n in Product_{k>=1} (1+x^k)^n.. Left to Solve, problem oeis-a270913. https://github.com/Volkopat/math/tree/main/results/oeis-a270913 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a270913,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A270913: Coefficient of x^n in Product\_(k>=1) (1+x^k)^n.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a270913},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a270913},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a270913, pull request 14671.}
}
```
