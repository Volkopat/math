# A397242: O.g.f. satisfies A(x) = exp( x + Sum_{n>=2} (n^2-1) * a(n)*x^n / n^2 ).

| | |
|---|---|
| Problem | `oeis-a397242` — https://lefttosolve.com/p/oeis-a397242 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A397242 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/64820 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n) is odd iff n+1 is a power of 2. · Conjecture: for n > 0, a(n) == 1 (mod 3) iff n+2 is of the form 3^k or 2*3^k. · Conjecture: for n > 0, a(n) == 2 (mod 3) iff n+2 is a sum of 2 distinct powers of 3 (A038464).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ a : ℕ → ℤ,
      a 0 = 1 →
      a 1 = 1 →
      (∀ n : ℕ, 2 ≤ n →
        (a n : ℚ) = (n : ℚ) * ((a (n - 1) : ℚ) +
          ∑ k ∈ Finset.Icc 2 (n - 1),
            ((k ^ 2 - 1 : ℕ) : ℚ) / (k : ℚ) * (a k : ℚ) * (a (n - k) : ℚ))) →
      (∀ n : ℕ, Odd (a n) ↔ ∃ k : ℕ, n + 1 = 2 ^ k) ∧
      (∀ n : ℕ, 1 ≤ n →
        ((a n : ZMod 3) = 1 ↔ (∃ k : ℕ, n + 2 = 3 ^ k) ∨ (∃ k : ℕ, n + 2 = 2 * 3 ^ k))) ∧
      (∀ n : ℕ, 1 ≤ n →
        ((a n : ZMod 3) = 2 ↔ ∃ j k : ℕ, j < k ∧ n + 2 = 3 ^ j + 3 ^ k))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A397242: O.g.f. satisfies A(x) = exp( x + Sum_{n>=2} (n^2-1) * a(n)*x^n / n^2 ).. Left to Solve, problem oeis-a397242. https://github.com/Volkopat/math/tree/main/results/oeis-a397242 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a397242,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A397242: O.g.f. satisfies A(x) = exp( x + Sum\_(n>=2) (n^2-1) * a(n)*x^n / n^2 ).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a397242},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a397242},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a397242, pull request 64820.}
}
```
