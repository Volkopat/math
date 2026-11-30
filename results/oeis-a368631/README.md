# A368631: Expansion of e.g.f. A(x) satisfying A(x/A(x)) = exp(x*A(x)^2).

| | |
|---|---|
| Problem | `oeis-a368631` — https://lefttosolve.com/p/oeis-a368631 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A368631 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/28903 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n) == 1 (mod 3) for n >= 0. · Conjecture: a(2*n) == 1 (mod 2) for n >= 0. · Conjecture: a(2*n+1) == 0 (mod 2) for n >= 1.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ (a : ℕ → ℤ) (A B : PowerSeries ℚ),
      A = PowerSeries.mk (fun n => (a n : ℚ) / (Nat.factorial n : ℚ)) →
      a 0 = 1 →
      A * B = 1 →
      PowerSeries.subst (PowerSeries.X * B) A =
        PowerSeries.subst (PowerSeries.X * A ^ 2) (PowerSeries.exp ℚ) →
      ∀ n : ℕ, a n % 3 = 1
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Only Hanna's first conjecture (a(n) == 1 mod 3) is formalized, faithfully: A(x/A(x)) = exp(x A(x)^2) with 1/A as B. The entry itself links Lien-Hung Su, 'Arithmetic of Implicit, Reflected, and Composed Generating Functions' (Zenodo 24366920, 2026-11-20), pp. 9 and 16. That paper proves the mod-9 pattern for A368631 (residues 7, 4, 1, all == 1 mod 3) and cites an earlier mod-6 proof in Su's Corollary 6.3. Both predate the site proof (2026-11-28).

Evidence cited by the reviewer: https://oeis.org/A368631, https://doi.org/10.5281/zenodo.24366920

## How to cite

D. Patil (2026). Lean 4 proof for: A368631: Expansion of e.g.f. A(x) satisfying A(x/A(x)) = exp(x*A(x)^2).. Left to Solve, problem oeis-a368631. https://github.com/Volkopat/math/tree/main/results/oeis-a368631 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a368631,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A368631: Expansion of e.g.f. A(x) satisfying A(x/A(x)) = exp(x*A(x)^2).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a368631},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a368631},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a368631, pull request 28903.}
}
```
