# A379764: G.f. A(x) satisfies Sum{n=-oo..+oo} (4^n*A(x)^n - 4*A(x))^(n+1) = 2*theta4(x) = 2*Sum_{n=-oo..+oo} (-x)^(n^2).

| | |
|---|---|
| Problem | `oeis-a379764` — https://lefttosolve.com/p/oeis-a379764 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A379764 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/24540 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjecture: for n > 0, a(n) is odd iff n is a square. · Conjecture: for n > 0, a(n) == (-1)^(n-1) (mod 4) iff n is a square, otherwise a(n) is divisible by 4 if n is nonsquare.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∃ A : PowerSeries ℤ, SatisfiesA379764 A) ∧
    (∀ A : PowerSeries ℤ, SatisfiesA379764 A →
      ∀ n : ℕ, 1 ≤ n →
        (Odd (A.coeff n) ↔ IsSquare n) ∧
        (A.coeff n ≡ (-1 : ℤ) ^ (n - 1) [ZMOD 4] ↔ IsSquare n) ∧
        (¬ IsSquare n → (4 : ℤ) ∣ A.coeff n))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A379764: G.f. A(x) satisfies Sum{n=-oo..+oo} (4^n*A(x)^n - 4*A(x))^(n+1) = 2*theta4(x) = 2*Sum_{n=-oo..+oo} (-x)^(n^2).. Left to Solve, problem oeis-a379764. https://github.com/Volkopat/math/tree/main/results/oeis-a379764 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a379764,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A379764: G.f. A(x) satisfies Sum(n=-oo..+oo) (4^n*A(x)^n - 4*A(x))^(n+1) = 2*theta4(x) = 2*Sum\_(n=-oo..+oo) (-x)^(n^2).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a379764},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a379764},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a379764, pull request 24540.}
}
```
