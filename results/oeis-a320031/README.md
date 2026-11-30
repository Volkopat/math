# A320031: Square array A(n,k), n >= 0, k >= 0, read by antidiagonals, where column k is the expansion of the e.g.f. exp(x)/(1 - k*x).

| | |
|---|---|
| Problem | `oeis-a320031` — https://lefttosolve.com/p/oeis-a320031 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A320031 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/47556 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> From Werner Schulte, Apr 14 2024: The LU decomposition of this array is given by the upper triangular matrix U which is the transpose of A007318 and the lower triangular matrix L = A371898, i.e., A(n, k) = Sum{i=0..k} binomial(k, i) * A371898(n, i). Conjecture: E.g.f. of row n is exp(x) * (Sum{k=0..n} A371898(n, k) * x^k / k!).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n k : ℕ,
      (a320031 n k : ℚ) / (k.factorial : ℚ) =
        ∑ i ∈ Finset.range (min k n + 1),
          (1 / ((k - i).factorial : ℚ)) * ((a371898 n i : ℚ) / (i.factorial : ℚ))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A320031: Square array A(n,k), n >= 0, k >= 0, read by antidiagonals, where column k is the expansion of the e.g.f. exp(x)/(1 - k*x).. Left to Solve, problem oeis-a320031. https://github.com/Volkopat/math/tree/main/results/oeis-a320031 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a320031,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A320031: Square array A(n,k), n >= 0, k >= 0, read by antidiagonals, where column k is the expansion of the e.g.f. exp(x)/(1 - k*x).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a320031},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a320031},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a320031, pull request 47556.}
}
```
