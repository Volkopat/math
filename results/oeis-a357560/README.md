# A357560: a(n) = the numerator of ( Sum_{k = 1..n} (-1)^(n+k)*(1/k)*binomial(n,k)* binomial(n+k,k)^2 ).

| | |
|---|---|
| Problem | `oeis-a357560` — https://lefttosolve.com/p/oeis-a357560 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A357560 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/16048 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> Conjecture: a(p-1) == 0 (mod p^4) for all primes p >= 7 (checked up to p = 499).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p : ℕ, p.Prime → 7 ≤ p → ((p : ℤ) ^ 4) ∣ a (p - 1)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A357560: a(n) = the numerator of ( Sum_{k = 1..n} (-1)^(n+k)*(1/k)*binomial(n,k)* binomial(n+k,k)^2 ).. Left to Solve, problem oeis-a357560. https://github.com/Volkopat/math/tree/main/results/oeis-a357560 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a357560,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A357560: a(n) = the numerator of ( Sum\_(k = 1..n) (-1)^(n+k)*(1/k)*binomial(n,k)* binomial(n+k,k)^2 ).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a357560},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a357560},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a357560, pull request 16048.}
}
```
