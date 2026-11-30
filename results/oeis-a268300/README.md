# A268300: G.f. satisfies: -1 = Product{n>=1} (1-x^n) * (1 - x^n/A(x)) * (1 - x^(n-1)*A(x)), where g.f. A(x) = Sum{n>=0} a(n)*2*(x/4)^n.

| | |
|---|---|
| Problem | `oeis-a268300` — https://lefttosolve.com/p/oeis-a268300 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A268300 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/31498 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> a(n) is odd iff n = 2^k for k>=0 or n=0 (conjecture). · Conjecture: Product_{n>=1} (1-x^n) * (1 + k*x^n/A(x)) * (1 + k*x^(n-1)*A(x)) yields an integer series for all integer k.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main : ∀ (B : PowerSeries ℤ),
    PowerSeries.constantCoeff B = 1 →
    (∀ r : ℕ, (if r = 0 then (-1 : ℤ) else 0) =
      PowerSeries.coeff r
        (∏ n ∈ Finset.Icc 1 (r + 1),
          (1 - (4 : PowerSeries ℤ) ^ n * PowerSeries.X ^ n) *
          (1 - (2 : PowerSeries ℤ) ^ (2 * n - 1) * PowerSeries.X ^ n * Ring.inverse B) *
          (1 - (2 : PowerSeries ℤ) ^ (2 * n - 1) * PowerSeries.X ^ (n - 1) * B))) →
    ∀ n : ℕ, Odd (PowerSeries.coeff n B) ↔ n = 0 ∨ ∃ k : ℕ, n = 2 ^ k
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Hanna's parity conjecture (a(n) odd iff n=0 or a power of 2) is formalized faithfully: rescaling A(x)=2B(x/4) and truncating the triple product are sound. A268301's g.f. is exactly the reciprocal 1/A(x), and its parity conjecture (odd iff n=2^k-1) was confirmed on the site at 13:29 UTC, before this merge (16:53). Mod 2 that gives B301 = C (Catalan), so B300 = 1/C = 1 + yC, i.e. this statement is a one-line corollary of the earlier site solve (reciprocal twin).

Evidence cited by the reviewer: https://oeis.org/A268300, https://oeis.org/A268301

## How to cite

D. Patil (2026). Lean 4 proof for: A268300: G.f. satisfies: -1 = Product{n>=1} (1-x^n) * (1 - x^n/A(x)) * (1 - x^(n-1)*A(x)), where g.f. A(x) = Sum{n>=0} a(n)*2*(x/4)^n.. Left to Solve, problem oeis-a268300. https://github.com/Volkopat/math/tree/main/results/oeis-a268300 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a268300,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A268300: G.f. satisfies: -1 = Product(n>=1) (1-x^n) * (1 - x^n/A(x)) * (1 - x^(n-1)*A(x)), where g.f. A(x) = Sum(n>=0) a(n)*2*(x/4)^n.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a268300},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a268300},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a268300, pull request 31498.}
}
```
