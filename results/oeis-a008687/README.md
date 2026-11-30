# A008687: Number of 1's in 2's complement representation of -n.

| | |
|---|---|
| Problem | `oeis-a008687` — https://lefttosolve.com/p/oeis-a008687 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A008687 |
| Status on Left to Solve | **Proof accepted by Lean; statement review pending** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/42743 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjecture: a(n)+1 is the length of the Hirzebruch (negative) continued fraction for the Stern-Brocot tree fraction A007305(n)/A007306(n).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n : ℕ, 2 ≤ n → hirzLen (sbFrac n).1 (sbFrac n).2 = a008687 n + 1
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A008687: Number of 1's in 2's complement representation of -n.. Left to Solve, problem oeis-a008687. https://github.com/Volkopat/math/tree/main/results/oeis-a008687 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a008687,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A008687: Number of 1's in 2's complement representation of -n.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a008687},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a008687},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a008687, pull request 42743.}
}
```
