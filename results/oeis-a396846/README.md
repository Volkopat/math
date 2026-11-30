# A396846: L.g.f. Sum{n>=1} a(n)*x^n/n = log(1+x + Sum{n>=2} 4*n/(4*n^2-1) * a(n)*x^n ).

| | |
|---|---|
| Problem | `oeis-a396846` — https://lefttosolve.com/p/oeis-a396846 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A396846 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31860 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n) == 1 (mod 3) iff n is a power of 3, otherwise a(n) is divisible by 3. · Conjecture: a(n) == [1,7,5,7] repeating (mod 8) for n >= 1.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ a : ℕ → ℤ, a 1 = 1 →
      (∀ n : ℕ, 2 ≤ n →
        (a n : ℚ) = ((4 * n ^ 2 - 1 : ℕ) : ℚ) *
          ((a (n - 1) : ℚ) +
            ∑ k ∈ Finset.Icc 2 (n - 1),
              (a (n - k) : ℚ) * (a k : ℚ) * (4 * (k : ℚ)) / ((4 * k ^ 2 - 1 : ℕ) : ℚ))) →
      ∀ n : ℕ, 1 ≤ n →
        a n ≡ (if n % 4 = 1 then 1 else if n % 4 = 3 then 5 else 7) [ZMOD 8]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Hanna's mod-8 conjecture [1,7,5,7] was already proved in Lean in trureturing (theorem hanna_conjecture, file first committed 2026-09-09, 0 sorry), long before this PR. Site statement matches the OEIS recurrence.

Evidence cited by the reviewer: https://oeis.org/A396846, https://github.com/the-omega-institute/trureturing/blob/dev/D5/S1/Recurrence/Parity/LogarithmicQuarterNormalizationModEight.lean, https://github.com/the-omega-institute/trureturing/blob/dev/Problems/oeis-a396846-logarithmic-quarter-normalization-mod-eight.md

## How to cite

D. Patil (2026). Lean 4 proof for: A396846: L.g.f. Sum{n>=1} a(n)*x^n/n = log(1+x + Sum{n>=2} 4*n/(4*n^2-1) * a(n)*x^n ).. Left to Solve, problem oeis-a396846. https://github.com/Volkopat/math/tree/main/results/oeis-a396846 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a396846,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A396846: L.g.f. Sum(n>=1) a(n)*x^n/n = log(1+x + Sum(n>=2) 4*n/(4*n^2-1) * a(n)*x^n ).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a396846},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a396846},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a396846, pull request 31860.}
}
```
