# A389475: G.f. A(x) satisfies A(3*x^2) = 2*x^2 + A(x)^2 - 2*A(x)^3.

| | |
|---|---|
| Problem | `oeis-a389475` — https://lefttosolve.com/p/oeis-a389475 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A389475 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/34115 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> (4.a) A(x)^3 == A(x^3) (mod 3) (conjecture). · (4.b) A(x)^2 == x^2 + 2*A(x^3) (mod 3) (conjecture).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ m : ℕ,
      (if m % 2 = 0 then (3 : ℚ) ^ (m / 2) * a389475 (m / 2) else 0) =
        (if m = 2 then 2 else 0) + conv a389475 a389475 m - 2 * conv (conv a389475 a389475) a389475 m) ∧
    (∀ n : ℕ,
      (a389475 n).den = 1 ∧
      (conv (conv a389475 a389475) a389475 n).den = 1 ∧
      (conv a389475 a389475 n).den = 1 ∧
      (conv (conv a389475 a389475) a389475 n).num % 3 =
        (if 3 ∣ n then (a389475 (n / 3)).num else 0) % 3 ∧
      (conv a389475 a389475 n).num % 3 =
        ((if n = 2 then 1 else 0) + 2 * (if 3 ∣ n then (a389475 (n / 3)).num else 0)) % 3)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Hanna's A389475 FORMULA (4.a) and (4.b) mod-3 congruences are already settled twice. trureturing proves them sorry-free (HannaTripleSquareFrobeniusModThree.lean, theorems result and resultFourB, first commit 2026-11-06). Ma–Zhang Zenodo 24409051 (21 Nov 2026) proves 'A389475 FORMULA (4.a),(4.b)', and Palomar lists the result. The site statement (recursive coefficients, functional equation, integrality and both congruences) matches.

Evidence cited by the reviewer: https://oeis.org/A389475, https://github.com/the-omega-institute/trureturing/blob/dev/D5/S1/Recurrence/Invariants/HannaTripleSquareFrobeniusModThree.lean, https://doi.org/10.5281/zenodo.24409051

## How to cite

D. Patil (2026). Lean 4 proof for: A389475: G.f. A(x) satisfies A(3*x^2) = 2*x^2 + A(x)^2 - 2*A(x)^3.. Left to Solve, problem oeis-a389475. https://github.com/Volkopat/math/tree/main/results/oeis-a389475 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a389475,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A389475: G.f. A(x) satisfies A(3*x^2) = 2*x^2 + A(x)^2 - 2*A(x)^3.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a389475},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a389475},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a389475, pull request 34115.}
}
```
