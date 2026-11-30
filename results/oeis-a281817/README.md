# A281817: a(n) = 2*Sum_{k odd} k!*Stirling2(n,k)/(k + 1).

| | |
|---|---|
| Problem | `oeis-a281817` — https://lefttosolve.com/p/oeis-a281817 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A281817 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/24089 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 23 |

## Problem as listed

> The numbers a(n) are derived from a formula for the numbers Bernoulli(n). Surprisingly, there also appears to be a connection between a(2*n) and Bernoulli(2*n - 2): we conjecture a(2*n) - 1 = integer * the denominator of Bernoulli(2*n - 2) = integer * (Product_{p prime, p - 1 | 2*n - 2} p) (checked up to n = 200). For example, a(14) - 1 = 956922611190 is divisible by 2*3*5*7*13 where 2, 3, 5, 7 and 13 are the primes p such that p - 1 divides 12, while a(18) - 1 = 241805428075379310 is divisible by 2*3*5*17 where 2, 3, 5 and 17 are the primes p such that p - 1 divides 16. · For prime p, a(p) = 1 (mod p). Conjecture: for prime p, a(2*p) = 1 (mod p).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ n : ℕ, 1 ≤ n → ∀ p : ℕ, p.Prime → (p - 1) ∣ (2 * n - 2) →
        ∃ m : ℤ, a (2 * n) - 1 = (p : ℚ) * m) ∧
    (∀ p : ℕ, p.Prime → ∃ m : ℤ, a (2 * p) - 1 = (p : ℚ) * m)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Bala's conjectures: den(B_{2n-2}) divides a(2n)-1, and a(2p) = 1 mod p. Xinjun Wang's Zenodo note (2026-05-29, linked from the entry) proves the first for all n>=2 (n=1 is trivial). The second is the case n=p of the first, since p-1 divides 2p-2. Known.

Evidence cited by the reviewer: https://oeis.org/A281817, https://doi.org/10.5281/zenodo.20441929

## How to cite

D. Patil (2026). Lean 4 proof for: A281817: a(n) = 2*Sum_{k odd} k!*Stirling2(n,k)/(k + 1).. Left to Solve, problem oeis-a281817. https://github.com/Volkopat/math/tree/main/results/oeis-a281817 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a281817,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A281817: a(n) = 2*Sum\_(k odd) k!*Stirling2(n,k)/(k + 1).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a281817},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a281817},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a281817, pull request 24089.}
}
```
