# A275654: a(n) = (5*n)!/((3*n)!*n!^2) * ((3*n/2)!*(7*n/2)!)/(5*n/2)!^2.

| | |
|---|---|
| Problem | `oeis-a275654` — https://lefttosolve.com/p/oeis-a275654 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A275654 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/36371 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> From Peter Bala, Mar 23 2022: a(n) = Sum_{k = 0..n} binomial(4*n-k-1,n-k)*binomial(5*n,k)^2. For n >= 1, a(n) = (7/5)*binomial(m*n,2*n)*binomial(m*n/2,2*n)* binomial(2*n,n)^2/binomial(m*n/2,n)^2 at m = -3. Se A352651 for the case m = 1. a(n) = [x^n] (1 - x)^(2*n) * P(5*n,(1 + x)/(1 - x)), where P(n,x) denotes the n-th Legendre polynomial. Cf. A275652. a(p) == a(1) (mod p^3) for primes p >= 5. Conjecture: The supercongruences a(n*p^k) == a(n*p^(k-1)) (mod p^(3*k)) hold for all primes p >= 5 and all positive integers n and k.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ p : ℕ, p.Prime → 5 ≤ p → ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ, 1 ≤ k →
      a (n * p ^ k) ≡ a (n * p ^ (k - 1)) [ZMOD ((p : ℤ) ^ (3 * k))]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> The statement faithfully encodes Bala's a(np^k) == a(np^(k-1)) mod p^(3k), p>=5. rbajaj5/a183068-supercongruence (DixonLegendreHalfBinomialTowers.md, by 2026-10-15) proves the whole Dixon-Legendre family, with A275652 (a=3) and A275654 (a=5) by name. This is the same treatment as the earlier verdict for A275652.

Evidence cited by the reviewer: https://oeis.org/A275654, https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/DixonLegendreHalfBinomialTowers.md

## How to cite

D. Patil (2026). Lean 4 proof for: A275654: a(n) = (5*n)!/((3*n)!*n!^2) * ((3*n/2)!*(7*n/2)!)/(5*n/2)!^2.. Left to Solve, problem oeis-a275654. https://github.com/Volkopat/math/tree/main/results/oeis-a275654 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a275654,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A275654: a(n) = (5*n)!/((3*n)!*n!^2) * ((3*n/2)!*(7*n/2)!)/(5*n/2)!^2.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a275654},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a275654},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a275654, pull request 36371.}
}
```
