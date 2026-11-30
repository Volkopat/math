# A370159: Coefficient of x^n in the expansion of ( (1+x) * (1+x+x^2)^2 )^n.

| | |
|---|---|
| Problem | `oeis-a370159` — https://lefttosolve.com/p/oeis-a370159 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A370159 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/15822 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> From Peter Bala, Oct 07 2026: a(n) = Sum_{k = 0..n} binomial(2*n-k,k)*binomial(2*n, n+k). The Gauss congruences hold; that is, a(n*p^r) == a(n*p^(r-1)) (mod p^r) for all primes p and positive integers n and r. Conjecture: the stronger supercongruences a(n*p^r) == a(n*p^(r-1)) (mod p^(2*r)) hold for all primes p >= 5 and positive integers n and r.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ p n r : ℕ, p.Prime → 5 ≤ p → 0 < n → 0 < r →
      a (n * p ^ r) ≡ a (n * p ^ (r - 1)) [ZMOD (p : ℤ) ^ (2 * r)]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Roberto Blanco Gómez, 'Exponential transforms and supercongruences ...', Zenodo 23430779 (2026-10-17): 'Theorem A proves the supercongruences modulo p^(2r) conjectured in: A350406, A350383, A386548, A370159 and A228960'. That is Bala's Oct 2026 conjecture here, six weeks before the site proof (2026-11-27). The statement is faithful (all p >= 5, n, r >= 1).

Evidence cited by the reviewer: https://zenodo.org/records/23430779, https://oeis.org/A370159

## How to cite

D. Patil (2026). Lean 4 proof for: A370159: Coefficient of x^n in the expansion of ( (1+x) * (1+x+x^2)^2 )^n.. Left to Solve, problem oeis-a370159. https://github.com/Volkopat/math/tree/main/results/oeis-a370159 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a370159,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A370159: Coefficient of x^n in the expansion of ( (1+x) * (1+x+x^2)^2 )^n.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a370159},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a370159},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a370159, pull request 15822.}
}
```
