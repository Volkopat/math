# A262732: a(n) = (1/n!) * (5*n)!/(5*n/2)! * (3*n/2)!/(3*n)!.

| | |
|---|---|
| Problem | `oeis-a262732` — https://lefttosolve.com/p/oeis-a262732 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A262732 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31311 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> From Peter Bala, Sep 15 2021: a(n) = [x^n] (1 + 4*x)^((5*n-1)/2) = 4^n*binomial((5*n-1)/2,n). a(p) == a(1) (mod p^3) for prime p >= 5. More generally, we conjecture that a(n*p^k) == a(n*p^(k-1)) (mod p^(3*k)) for prime p >= 5 and positive integers n and k.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p n k : ℕ, p.Prime → 5 ≤ p → 1 ≤ n → 1 ≤ k →
    a (n * p ^ k) ≡ a (n * p ^ (k - 1)) [ZMOD (p : ℤ) ^ (3 * k)]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Faithful: Bala's 2021 conjecture a(np^k) == a(np^(k-1)) mod p^(3k) for p >= 5, with a(n) given by Manyama's binomial sum (which equals [x^n]((1+x)^5/(1-x)^3)^n). The rbajaj5 public notes ('Odd-unit block towers', before 2026-10-15) prove A_m(N) = [x^N]((1+x)^m/(1-x)^(m-2))^N for every m >= 2. They name A262732 (m=5) and A091527 (m=3) as the closed cases. Known.

Evidence cited by the reviewer: https://oeis.org/A262732, https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/OddUnitBlockFrobeniusTowers.md

## How to cite

D. Patil (2026). Lean 4 proof for: A262732: a(n) = (1/n!) * (5*n)!/(5*n/2)! * (3*n/2)!/(3*n)!.. Left to Solve, problem oeis-a262732. https://github.com/Volkopat/math/tree/main/results/oeis-a262732 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a262732,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A262732: a(n) = (1/n!) * (5*n)!/(5*n/2)! * (3*n/2)!/(3*n)!.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a262732},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a262732},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a262732, pull request 31311.}
}
```
