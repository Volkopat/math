# A188484: Numbers n (other than powers of 2) such that abs(abundance(n)) is an odd square.

| | |
|---|---|
| Problem | `oeis-a188484` — https://lefttosolve.com/p/oeis-a188484 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A188484 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | disproof (the formal statement is false) |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26743 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 41 |

## Problem as listed

> Superset of Kravitz conjecture counterexamples (A188486). Abundances of these numbers are A188487.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n : ℕ, 1 ≤ n → ¬ ∃ k : ℕ, abundance n = ((2 * k + 1 : ℕ) : ℤ) ^ 2
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-12-01)

> Night review: Not open: the OEIS entry A188484 itself records the resolution: the entry is a superset of known Kravitz conjecture counterexamples (A188486); 15-line disproof.

Evidence cited by the reviewer: https://oeis.org/A188484

## How to cite

D. Patil (2026). Lean 4 disproof for: A188484: Numbers n (other than powers of 2) such that abs(abundance(n)) is an odd square.. Left to Solve, problem oeis-a188484. https://github.com/Volkopat/math/tree/main/results/oeis-a188484 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a188484,
  author       = {Patil, D.},
  title        = {Lean 4 disproof for: A188484: Numbers n (other than powers of 2) such that abs(abundance(n)) is an odd square.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a188484},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a188484},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a188484, pull request 26743.}
}
```
