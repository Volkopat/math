# A182960: G.f.: exp( Sum_{n>=1} C(6n-1,2n-1)*x^n/n ).

| | |
|---|---|
| Problem | `oeis-a182960` — https://lefttosolve.com/p/oeis-a182960 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A182960 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/29953 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> The sequence defined by b(n) := [x^n] A(x)^n begins [1, 5, 215, 10463, 537287, 28435880, 1534398353, 83920389642, ...] and conjecturally satisfies the congruence b(p) == b(1) (mod p^3) for prime p >= 5 (checked up to p = 101).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p : ℕ, p.Prime → 5 ≤ p →
    ∃ c : ℤ, b p - b 1 = ((p : ℚ) ^ 3) * (c : ℚ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Faithful (a(n) via the log-derivative recursion of exp(Sum C(6n-1,2n-1)x^n/n), b(n)=[x^n]A^n, b(p)-b(1) in p^3 Z for p>=5). But Roberto Blanco Gomez, 'Full supercongruence towers for exponential transforms of factorial ratios...' (Zenodo 23433599, 2026-10-17) lists A182960 among the Bala conjectures it proves for all levels (p>=5). The site proof (Jacobsthal-Kazandzidis route) came on 2026-11-28.

Evidence cited by the reviewer: https://oeis.org/A182960, https://doi.org/10.5281/zenodo.23433599

## How to cite

D. Patil (2026). Lean 4 proof for: A182960: G.f.: exp( Sum_{n>=1} C(6n-1,2n-1)*x^n/n ).. Left to Solve, problem oeis-a182960. https://github.com/Volkopat/math/tree/main/results/oeis-a182960 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a182960,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A182960: G.f.: exp( Sum\_(n>=1) C(6n-1,2n-1)*x^n/n ).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a182960},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a182960},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a182960, pull request 29953.}
}
```
