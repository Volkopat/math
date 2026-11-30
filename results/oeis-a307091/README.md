# A307091: a(n) = Sum_{k=0..floor(n/2)} (-1)^k * binomial(n,2*k)^2.

| | |
|---|---|
| Problem | `oeis-a307091` — https://lefttosolve.com/p/oeis-a307091 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A307091 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/14813 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> From Peter Bala, Mar 17 2023: n*(n-1)*(6*n^2-24*n+23)a(n) = 4*(n-1)*(2*n-3)*(3*n^2-9*n+4)*a(n-1) - 4*(3*n^2-9*n+4)*(2*n-3)^2*a(n-2) - 8*(n-2)*(2*n-3)*(3*n^2-9*n+4)*a(n-3) - 4*(n-2)*(n-3)*(6*n^2-12*n+5)*a(n-4) with a(0) = 1, a(1) = 1, a(2) = 0 and a(3) = -8. a(n) = hypergeom([(1-n)/2, (1-n)/2, -n/2, -n/2], [1/2, 1/2, 1], -1). Conjecture: the supercongruence a(n*p^r) == a(n*p^(r-1)) (mod p^(2*r)) holds for positive integers n and r and all primes p >= 3.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ p n r : ℕ, p.Prime → 3 ≤ p → 0 < n → 0 < r →
      a (n * p ^ r) ≡ a (n * p ^ (r - 1)) [ZMOD (p : ℤ) ^ (2 * r)]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a307091.pdf`](oeis-a307091.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Faithful: a(n) = sum (-1)^k C(n,2k)^2 and Bala's (Mar 2023) a(n p^r) == a(n p^(r-1)) mod p^(2r) for odd primes p and n,r>=1. The proof is termwise: terms with p not dividing k vanish mod p^(2r) since p^r | C(N,j), and a Jacobsthal-type block-factorial argument gives C(pA,pB)^2 == C(A,B)^2 mod p^(2r) for the rest. No prior proof found (web search; GitHub code search was rate-limited). Second review: Fidelity: a(n)=sum_k (-1)^k C(n,2k)^2 in Z; Bala's a(np^r)==a(np^(r-1)) mod p^(2r) for primes p>=3, n,r>=1 (p=2 excluded as in the entry). Prior (local sweep): A-number absent from trureturing file names (90,655, ls-tree at fetch), thatnealpatel tree, np/rb/trur id lists, Blanco Gomez bg.txt, joaquimmj paper + repo, Cohen paper/table, Kallat dir, blakestone tree, Munoz claims.json; absent from 28 isitsolved journal papers (2611.00206-00361, html+md) and iis_amap; no site proof of a sister entry with the same statement. Not covered by the Kallat or Dubickas family theorems. Triviality: none.

Evidence cited by the reviewer: https://oeis.org/A307091, https://oeis.org/A307091, origin/main 6fd10cfbb20434301999855ca7cfc0fb8923fde6: statements/oeis-a307091.lean, proofs/oeis-a307091.lean, Bala's 2023 supercongruence (including p=3) is stated faithfully. No prior proof found; not routine.

## How to cite

D. Patil (2026). Lean 4 proof for: A307091: a(n) = Sum_{k=0..floor(n/2)} (-1)^k * binomial(n,2*k)^2.. Left to Solve, problem oeis-a307091. https://github.com/Volkopat/math/tree/main/results/oeis-a307091 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a307091,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A307091: a(n) = Sum\_(k=0..floor(n/2)) (-1)^k * binomial(n,2*k)^2.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a307091},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a307091},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a307091, pull request 14813.}
}
```
