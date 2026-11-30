# A166602: Numbers k such that Sum{i=1..k} i^2 divides Product{i=1..k} i^2.

| | |
|---|---|
| Problem | `oeis-a166602` — https://lefttosolve.com/p/oeis-a166602 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A166602 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/34403 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> The b-files suggest conjecturally that this is 1 plus the terms in A067656.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ k : ℕ, 1 ≤ k →
    ((∑ i ∈ Finset.Icc 1 k, i ^ 2) ∣ (∏ i ∈ Finset.Icc 1 k, i ^ 2) ↔
      k = 1 ∨ (k.factorial : ℚ) * bernoulli (2 * k) ∈ Set.range (Int.cast : ℤ → ℚ))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Cross-referenced A067656 already states both equivalences in its comment/formula lines (Adamchuk 2006): n!B(2n) is an integer iff n+1 and 2n+1 are not prime, and for n>1 iff n(n+1)(2n+1)/6 divides (n!)^2. Mathar's conjecture is exactly the combination; it also follows quickly from von Staudt-Clausen. Known.

Evidence cited by the reviewer: https://oeis.org/A067656, https://oeis.org/A166602

## How to cite

D. Patil (2026). Lean 4 proof for: A166602: Numbers k such that Sum{i=1..k} i^2 divides Product{i=1..k} i^2.. Left to Solve, problem oeis-a166602. https://github.com/Volkopat/math/tree/main/results/oeis-a166602 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a166602,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A166602: Numbers k such that Sum(i=1..k) i^2 divides Product(i=1..k) i^2.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a166602},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a166602},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a166602, pull request 34403.}
}
```
