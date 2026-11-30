# A053031: Numbers with 1 zero in Fibonacci numbers mod m.

| | |
|---|---|
| Problem | `oeis-a053031` — https://lefttosolve.com/p/oeis-a053031 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A053031 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/24086 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: m is on this list iff m is an odd number all of whose factors are on this list or m is 2 or 4 times such an odd number.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ m : ℕ, 1 ≤ m →
      (fibZeros m = 1 ↔
        (Odd m ∧ ∀ p : ℕ, p.Prime → p ∣ m → fibZeros p = 1) ∨
        (∃ k : ℕ, (m = 2 * k ∨ m = 4 * k) ∧ Odd k ∧
          ∀ p : ℕ, p.Prime → p ∣ k → fibZeros p = 1))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> The characterization (one zero per Pisano period iff m is odd with all prime factors in the list, or 2 or 4 times such a number) is formalized faithfully, with m = 1 handled. But Benfield and Lippard, 'Connecting Zeros in Pisano Periods to Prime Factors of K-Fibonacci Numbers' (arXiv:2407.20048, 2024, linked from the entry), state it as Conjecture 1.2 and prove it as a reformulation in Theorems 2.9-2.11. So it was settled before the PR.

Evidence cited by the reviewer: https://oeis.org/A053031, https://arxiv.org/abs/2407.20048

## How to cite

D. Patil (2026). Lean 4 proof for: A053031: Numbers with 1 zero in Fibonacci numbers mod m.. Left to Solve, problem oeis-a053031. https://github.com/Volkopat/math/tree/main/results/oeis-a053031 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a053031,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A053031: Numbers with 1 zero in Fibonacci numbers mod m.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a053031},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a053031},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a053031, pull request 24086.}
}
```
