# A345013: Triangle read by rows, related to clusters of type D.

| | |
|---|---|
| Problem | `oeis-a345013` — https://lefttosolve.com/p/oeis-a345013 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A345013 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/26839 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> From Peter Bala, Jun 24 2023: As conjectured above by Chapoton we have Sum{k = 0..n-1} T(n,k)*(x - 1)^k = Sum{k = 0..n-1} A062196(n-1,k)*x^k and Sum_{k = 0..n-1} T(n,k)*(-2)^k = (-1)^floor(n/2)*A089849(n) for n >= 1 (both easily verified using the WZ algorithm).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ (n : ℕ), 1 ≤ n → ∀ x : ℤ,
      (∑ k ∈ Finset.range n, (T345013 n k : ℤ) * (x - 1) ^ k) =
        ∑ k ∈ Finset.range n, (A062196 (n - 1) k : ℤ) * x ^ k) ∧
    (∀ (n : ℕ), 1 ≤ n →
      (∑ k ∈ Finset.range n, (T345013 n k : ℤ) * (-2 : ℤ) ^ k) =
        (-1 : ℤ) ^ (n / 2) * (A089849 n : ℤ))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A345013: Triangle read by rows, related to clusters of type D.. Left to Solve, problem oeis-a345013. https://github.com/Volkopat/math/tree/main/results/oeis-a345013 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a345013,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A345013: Triangle read by rows, related to clusters of type D.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a345013},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a345013},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a345013, pull request 26839.}
}
```
