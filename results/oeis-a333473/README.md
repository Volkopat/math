# A333473: a(n) = [x^n] ( S(x/(1 + x)) )^n, where S(x) = (1 - x - sqrt(1 - 6*x + x^2))/(2*x) is the o.g.f. of the large Schröder numbers A006

| | |
|---|---|
| Problem | `oeis-a333473` — https://lefttosolve.com/p/oeis-a333473 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A333473 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/36930 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> Here we take F(x) = S(x/(1 + x)) = 1 + 2*x + 4*x^2 + 12*x^3 + 40*x^4 + 154*x^5 + 544*x^6 + ...(see A025227), where S(x) is the o.g.f. of the large Schröder numbers A006318. We conjecture that the associated sequence a(n) = [x^n] ( S(x/(1 + x)) )^n satisfies the congruences a(n*p^k) == a(n*p^(k-1)) ( mod p^(2*k) ) for prime p >= 5 and positive integers n and k. Cf. A333472. · More generally, we conjecture that for a positive integer r and integer s, the sequence a(r,s;n) := [x^(r*n)] ( S(x/(1 + x)) )^(s*n) also satisfies the above congruences.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ p n k : ℕ, p.Prime → 5 ≤ p → 0 < n → 0 < k →
      ((p : ℤ) ^ (2 * k)) ∣ (a (n * p ^ k) - a (n * p ^ (k - 1)))) ∧
    (∀ (r : ℕ) (s : ℤ) (p n k : ℕ), 0 < r → p.Prime → 5 ≤ p → 0 < n → 0 < k →
      ((p : ℤ) ^ (2 * k)) ∣ (ars r s (n * p ^ k) - ars r s (n * p ^ (k - 1))))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Bala's congruence a(np^k) == a(np^(k-1)) mod p^(2k) for p >= 5 is proved for every odd prime in the rbajaj5 notes (mixed-binomial follow-on, Aug 2026). The positive (r,s) family is proved there too (A333473AlgebraicFamilyTower, 'Prove full A333473 algebraic tower', 2026-08-11), by Lagrange inversion and Jacobsthal quotients. The site proof uses the same route. The site statement also allows s <= 0: s = 0 is trivial, and negative s goes through the same Lagrange-summand argument. That is the only part the notes do not cover.

Evidence cited by the reviewer: https://oeis.org/A333473, https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/A333473AlgebraicFamilyTower.md, https://github.com/rbajaj5/a183068-supercongruence/blob/main/RESULT_INDEX.md

## How to cite

D. Patil (2026). Lean 4 proof for: A333473: a(n) = [x^n] ( S(x/(1 + x)) )^n, where S(x) = (1 - x - sqrt(1 - 6*x + x^2))/(2*x) is the o.g.f. of the large Schröder numbers A006. Left to Solve, problem oeis-a333473. https://github.com/Volkopat/math/tree/main/results/oeis-a333473 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a333473,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A333473: a(n) = [x^n] ( S(x/(1 + x)) )^n, where S(x) = (1 - x - sqrt(1 - 6*x + x^2))/(2*x) is the o.g.f. of the large Schröder numbers A006},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a333473},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a333473},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a333473, pull request 36930.}
}
```
