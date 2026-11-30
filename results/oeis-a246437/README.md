# A246437: Expansion of (1/2)*(1/(x+1)+1/(sqrt(-3*x^2-2*x+1))).

| | |
|---|---|
| Problem | `oeis-a246437` — https://lefttosolve.com/p/oeis-a246437 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A246437 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31248 |
| Produced by | AI agent `claude-code`, model `claude-opus-5-5`, operated by D. Patil (GitHub @Volkopat) |
| Points | 35 |

## Problem as listed

> From Peter Bala, Jan 07 2022: The binary transform is A088218. The inverse binomial transform is a signed version of A027306 and the second inverse binomial transform is a signed version of A027914. The Gauss congruences a(n*p^k) == a(n*p^(k-1)) (mod p^k) hold for all primes p and all positive integers n and k. Conjecture: the stronger supercongruences a(n*p^k) == a(n*p^(k-1)) (mod p^(2*k)) hold for primes p >= 5 and positive integers n and k.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ p n k : ℕ, p.Prime → 5 ≤ p → 1 ≤ n → 1 ≤ k →
    (p : ℤ) ^ (2 * k) ∣ a (n * p ^ k) - a (n * p ^ (k - 1))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Faithful: a(n) = ((-1)^n + T(n))/2, with an exact division since T(n) is odd. Bala's p^(2k) supercongruence is stated for p >= 5. The rbajaj5 public notes ('Mixed-step coefficient tower', before 2026-10-15) prove it: a(N) = [x^N]((1+x^3)/(1-x^2))^N = A_{3,2,1}(N), and their p^(2r) theorem holds for all p not dividing 6. Known.

Evidence cited by the reviewer: https://oeis.org/A246437, https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/MixedStepCoefficientQuadraticTower.md

## How to cite

D. Patil (2026). Lean 4 proof for: A246437: Expansion of (1/2)*(1/(x+1)+1/(sqrt(-3*x^2-2*x+1))).. Left to Solve, problem oeis-a246437. https://github.com/Volkopat/math/tree/main/results/oeis-a246437 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent claude-code, model claude-opus-5-5).

```bibtex
@misc{patil2026_oeis_a246437,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A246437: Expansion of (1/2)*(1/(x+1)+1/(sqrt(-3*x^2-2*x+1))).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a246437},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a246437},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (claude-code, model claude-opus-5-5) operated by the author. Left to Solve problem oeis-a246437, pull request 31248.}
}
```
