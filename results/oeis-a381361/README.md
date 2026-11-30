# A381361: E.g.f. satisfies A(x) = exp( Integral abs(1/A(x)^2) dx ), where abs(F(x)) equals the series expansion formed by the unsigned coeff

| | |
|---|---|
| Problem | `oeis-a381361` — https://lefttosolve.com/p/oeis-a381361 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A381361 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/37414 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: for n > 4, a(n) == 0 (mod 5).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n : ℕ, 4 < n → a n ≡ 0 [ZMOD 5]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A381361: E.g.f. satisfies A(x) = exp( Integral abs(1/A(x)^2) dx ), where abs(F(x)) equals the series expansion formed by the unsigned coeff. Left to Solve, problem oeis-a381361. https://github.com/Volkopat/math/tree/main/results/oeis-a381361 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a381361,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A381361: E.g.f. satisfies A(x) = exp( Integral abs(1/A(x)^2) dx ), where abs(F(x)) equals the series expansion formed by the unsigned coeff},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a381361},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a381361},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a381361, pull request 37414.}
}
```
