# A183068: Central terms of triangle A183065.

| | |
|---|---|
| Problem | `oeis-a183068` — https://lefttosolve.com/p/oeis-a183068 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A183068 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26214 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 23 |

## Problem as listed

> From Peter Bala, Jul 15 2024: a(n) = binomial(2*n, n)*Sum{k = 0..n} binomial(n, k)^2*binomial(2*n+2*k, 2*k)* binomial(2*k, k) = Sum{k = 0..n} (2*n+2*k)!/(k!^4*(n-k)!^2). Cf. A002897(n) = Sum{k = 0..n} (2*n+k)!/(k!^3*(n-k)!^2) and A005258(n) = n!*Sum{k = 0..n} (n+k)!/(k!^3*(n-k)!^2). a(n) = binomial(2*n, n)*hypergeom([-n, -n, n+1, n+1/2], [1, 1, 1], 4). Conjecture: the supercongruence a(n*p^r) == a(n*p^(r-1)) (mod p^(2*r)) holds for all primes p and positive integers n and r

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ p n r : ℕ, p.Prime → 1 ≤ n → 1 ≤ r →
      ((p : ℤ) ^ (2 * r)) ∣ ((a (n * p ^ r) : ℤ) - (a (n * p ^ (r - 1)) : ℤ))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A183068: Central terms of triangle A183065.. Left to Solve, problem oeis-a183068. https://github.com/Volkopat/math/tree/main/results/oeis-a183068 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a183068,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A183068: Central terms of triangle A183065.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a183068},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a183068},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a183068, pull request 26214.}
}
```
