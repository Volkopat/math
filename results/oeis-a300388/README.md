# A300388: The number of paths of length 11*n from the origin to the line y = 2*x/9 with unit East and North steps that stay below the line o

| | |
|---|---|
| Problem | `oeis-a300388` — https://lefttosolve.com/p/oeis-a300388 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A300388 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/30120 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> The sequence defined by b(n) := [x^n] A(x)^n begins [1, 5, 715, 116213, 19954187, 3532860880, 637870220023, 116749388814357, ...] and conjecturally satisfies the congruence b(p) == b(1) (mod p^3) for prime p >= 5 except for p = 11 (checked up to p = 101).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p : ℕ, p.Prime → 5 ≤ p → p ≠ 11 →
    ∃ z : ℤ, (z : ℚ) = b p ∧ (p : ℤ) ^ 3 ∣ z - 5
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a300388.pdf`](oeis-a300388.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Bala's congruence b(p) == b(1) = 5 mod p^3 for primes p>=5, p != 11, with b(n) = [x^n] A(x)^n and a(n) from Bizley's recurrence, is stated faithfully (b(p) is asserted to be an integer). I checked b(p) mod p^3 for p < 60 (p = 11 fails, as excluded). The proof uses Jacobsthal-Kazandzidis binomial congruences, with base lemmas reused from this site's earlier A375180 proof; the A300388 result itself is new. The sister A300386 (k=7) was solved on the site later the same day. No prior proof found. Second review: A Jacobsthal-Kazandzidis argument; the base lemmas come from this site's own A375180 proof. No earlier proof of this case found.

Evidence cited by the reviewer: https://oeis.org/A300388, https://oeis.org/A300388, https://oeis.org/A060941, https://oeis.org/A300386

## How to cite

D. Patil (2026). Lean 4 proof for: A300388: The number of paths of length 11*n from the origin to the line y = 2*x/9 with unit East and North steps that stay below the line o. Left to Solve, problem oeis-a300388. https://github.com/Volkopat/math/tree/main/results/oeis-a300388 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a300388,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A300388: The number of paths of length 11*n from the origin to the line y = 2*x/9 with unit East and North steps that stay below the line o},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a300388},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a300388},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a300388, pull request 30120.}
}
```
