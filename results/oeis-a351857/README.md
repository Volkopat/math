# A351857: Number of nonnegative integer solutions to n = x1 + x2 + ... + x(2*n) + 2*y1 + 2*y2 + ... + 2*y(2*n).

| | |
|---|---|
| Problem | `oeis-a351857` — https://lefttosolve.com/p/oeis-a351857 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A351857 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26276 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 23 |

## Problem as listed

> Conjecture: the supercongruences a(n*p^k) == a(n*p^(k-1)) (mod p^(3*k)) hold for all primes p >= 5 and positive integers n and k.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ p n k : ℕ, p.Prime → 5 ≤ p → 1 ≤ n → 1 ≤ k →
      ((p : ℤ) ^ (3 * k)) ∣ (a (n * p ^ k) - a (n * p ^ (k - 1)))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A351857: Number of nonnegative integer solutions to n = x1 + x2 + ... + x(2*n) + 2*y1 + 2*y2 + ... + 2*y(2*n).. Left to Solve, problem oeis-a351857. https://github.com/Volkopat/math/tree/main/results/oeis-a351857 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a351857,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A351857: Number of nonnegative integer solutions to n = x1 + x2 + ... + x(2*n) + 2*y1 + 2*y2 + ... + 2*y(2*n).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a351857},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a351857},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a351857, pull request 26276.}
}
```
