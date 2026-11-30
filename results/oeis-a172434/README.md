# A172434: G.f.: Sum{n>=0} a(n)*x^n/n!^4 = [ Sum{n>=0} x^n/n!^4 ]^3.

| | |
|---|---|
| Problem | `oeis-a172434` — https://lefttosolve.com/p/oeis-a172434 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A172434 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26243 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: the supercongruences a(n*p^k) == a(n*p^(k-1)) (mod p^(3*k)) hold for primes p >= 5 and positive integers n and k. Extending the sequence to negative n via a(-n) = Sum{k = 0..n} C(-n,k)^4 * Sum{j = 0..k} C(k,j)^4 produces the sequence [1, 3, 1491, 1663491, 2742551763, 5400215949753, 12106456954153971, 29631476653021123107, ...], which appears to satisfy the same supercongruences. Cf. A141057.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ p : ℕ, p.Prime → 5 ≤ p → ∀ n k : ℕ, 0 < n → 0 < k →
      ((p : ℤ) ^ (3 * k)) ∣ (a (n * p ^ k) - a (n * p ^ (k - 1)))) ∧
    (∀ p : ℕ, p.Prime → 5 ≤ p → ∀ n k : ℕ, 0 < n → 0 < k →
      ((p : ℤ) ^ (3 * k)) ∣ (aneg (n * p ^ k) - aneg (n * p ^ (k - 1))))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a172434.pdf`](oeis-a172434.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Bala's Aug 2026 conjecture: a(np^k) == a(np^(k-1)) mod p^(3k) for p >= 5, and the same for the negative extension a(-n) = Sum C(-n,k)^4 Sum C(k,j)^4. The statement is faithful: Ring.choose(-n,k) is the generalized binomial, and aneg reproduces Bala's values 1, 3, 1491, 1663491. I checked both claims numerically for p = 5..13, k = 1,2. I found no prior proof. The cube analogue in A141057 (Bala 2022) is still listed as a conjecture. The proof is a genuine Jacobsthal-Kazandzidis p-adic argument. Second review: Faithful formalization of both of Bala's claims; the fourth-power case is a direct analog of the A141057 result proved in arXiv:2608.11941 with the same technique, so the novelty is modest, but neither claim of A172434 (nor the negative extension) is settled anywhere I could find.

Evidence cited by the reviewer: https://oeis.org/A172434, https://oeis.org/A141057, https://oeis.org/A005260, https://oeis.org/A172434, https://oeis.org/A141057, https://arxiv.org/abs/2608.11941

## How to cite

D. Patil (2026). Lean 4 proof for: A172434: G.f.: Sum{n>=0} a(n)*x^n/n!^4 = [ Sum{n>=0} x^n/n!^4 ]^3.. Left to Solve, problem oeis-a172434. https://github.com/Volkopat/math/tree/main/results/oeis-a172434 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a172434,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A172434: G.f.: Sum(n>=0) a(n)*x^n/n!^4 = [ Sum(n>=0) x^n/n!^4 ]^3.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a172434},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a172434},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a172434, pull request 26243.}
}
```
