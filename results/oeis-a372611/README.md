# A372611: Expansion of (1 + 3*x) / ((1 - 2*x)*sqrt(1 - 4*x)).

| | |
|---|---|
| Problem | `oeis-a372611` — https://lefttosolve.com/p/oeis-a372611 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A372611 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/15287 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: For p Pythagorean prime (A002144), a(p) - 7 == 0 (mod p). · Conjecture: For p prime of the form 4*k + 3 (A002145), a(p) + 3 == 0 (mod p).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ p : ℕ, p.Prime → p % 4 = 1 → (p : ℤ) ∣ (a p - 7)) ∧
    (∀ p : ℕ, p.Prime → p % 4 = 3 → (p : ℤ) ∣ (a p + 3))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A372611: Expansion of (1 + 3*x) / ((1 - 2*x)*sqrt(1 - 4*x)).. Left to Solve, problem oeis-a372611. https://github.com/Volkopat/math/tree/main/results/oeis-a372611 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a372611,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A372611: Expansion of (1 + 3*x) / ((1 - 2*x)*sqrt(1 - 4*x)).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a372611},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a372611},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a372611, pull request 15287.}
}
```
