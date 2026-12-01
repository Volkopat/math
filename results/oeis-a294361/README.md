# A294361: E.g.f.: exp(Sum_{n>=1} sigma(n) * x^n).

| | |
|---|---|
| Problem | `oeis-a294361` — https://lefttosolve.com/p/oeis-a294361 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A294361 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/28937 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 23 |

## Problem as listed

> From Peter Bala, Nov 14 2017: The terms of the sequence appear to be of the form 6*m + 1. It appears that the sequence taken modulo 10 is periodic with period 5. More generally, we conjecture that for k = 2,3,4,... the sequence a(n+k) - a(n) is divisible by k: if true, then for each k the sequence a(n) taken modulo k would be periodic with the exact period dividing k. · From Peter Bala, Mar 28 2022: The above conjectures are true. See the Bala link. a(7*n+2) == 0 (mod 7); a(11*n+9) == 0 (mod 11); a(13*n+11) == 0 (mod 13).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ n : ℕ, a n % 6 = 1) ∧
    (∀ n : ℕ, a (n + 5) % 10 = a n % 10) ∧
    (∀ k : ℕ, 2 ≤ k → ∀ n : ℕ, a (n + k) ≡ a n [MOD k])
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-12-01)

> Night review: Not open: the OEIS entry A294361 itself records the resolution: 'The above conjectures are true. See the Bala link.'; 521-line proof.

Evidence cited by the reviewer: https://oeis.org/A294361

## How to cite

D. Patil (2026). Lean 4 proof for: A294361: E.g.f.: exp(Sum_{n>=1} sigma(n) * x^n).. Left to Solve, problem oeis-a294361. https://github.com/Volkopat/math/tree/main/results/oeis-a294361 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a294361,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A294361: E.g.f.: exp(Sum\_(n>=1) sigma(n) * x^n).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a294361},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a294361},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a294361, pull request 28937.}
}
```
