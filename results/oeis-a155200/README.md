# A155200: G.f.: A(x) = exp( Sum_{n>=1} 2^(n^2) * x^n/n ), a power series in x with integer coefficients.

| | |
|---|---|
| Problem | `oeis-a155200` — https://lefttosolve.com/p/oeis-a155200 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A155200 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31076 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjecture: highest exponent of 2 dividing a(n) = A000120(n) = number of 1's in binary expansion of n, so that a(n)/2^A000120(n) is odd for n >= 0.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n : ℕ, ∃ m : ℕ, Odd m ∧ a n = ((2 ^ (Nat.digits 2 n).sum * m : ℕ) : ℚ)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-12-01)

> Night review: Not open: the OEIS entry A155200 itself records the resolution: links Sela Fried, 'Further proofs of conjectures from the OEIS' (arXiv:2607.24832, p. 42); 793-line proof.

Evidence cited by the reviewer: https://oeis.org/A155200

## How to cite

D. Patil (2026). Lean 4 proof for: A155200: G.f.: A(x) = exp( Sum_{n>=1} 2^(n^2) * x^n/n ), a power series in x with integer coefficients.. Left to Solve, problem oeis-a155200. https://github.com/Volkopat/math/tree/main/results/oeis-a155200 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a155200,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A155200: G.f.: A(x) = exp( Sum\_(n>=1) 2^(n^2) * x^n/n ), a power series in x with integer coefficients.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a155200},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a155200},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a155200, pull request 31076.}
}
```
