# A262415: Number of (n+1) X (3+1) 0..1 arrays with each row divisible by 3 and column not divisible by 3, read as a binary number with top a

| | |
|---|---|
| Problem | `oeis-a262415` — https://lefttosolve.com/p/oeis-a262415 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A262415 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/27625 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Dec 31 2018: G.f.: 3*x*(2 + 3*x - 18*x^2) / ((1 - 3*x)*(1 + 3*x)*(1 - 6*x)). a(n) = 3^(n-1) * (2^(n+3) - 2) / 2 for n even. a(n) = 3^(n-1) * (2^(n+3) - 4) / 2 for n odd.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - 3 * PowerSeries.X) * (1 + 3 * PowerSeries.X) * (1 - 6 * PowerSeries.X) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A262415 n : ℤ)) =
      3 * PowerSeries.X * (2 + 3 * PowerSeries.X - 18 * PowerSeries.X ^ 2) ∧
    (∀ n : ℕ, 1 ≤ n →
      2 * A262415 n =
        if Even n then 3 ^ (n - 1) * (2 ^ (n + 3) - 2)
        else 3 ^ (n - 1) * (2 ^ (n + 3) - 4))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a262415.pdf`](oeis-a262415.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Barker's g.f. and parity closed forms for (n+1) X 4 binary arrays with every row divisible by 3 and no column divisible by 3 (binary, top/left most significant). The definition is faithful, and my mod-3 transfer count matches the data and both closed forms for n <= 24. Routine; no prior proof found. Second review: Finite-state count (6 admissible 4-bit rows, column residues mod 3); routine rational g.f.

Evidence cited by the reviewer: https://oeis.org/A262415, https://oeis.org/A262420, https://oeis.org/A262415, https://oeis.org/A262420

## How to cite

D. Patil (2026). Lean 4 proof for: A262415: Number of (n+1) X (3+1) 0..1 arrays with each row divisible by 3 and column not divisible by 3, read as a binary number with top a. Left to Solve, problem oeis-a262415. https://github.com/Volkopat/math/tree/main/results/oeis-a262415 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a262415,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A262415: Number of (n+1) X (3+1) 0..1 arrays with each row divisible by 3 and column not divisible by 3, read as a binary number with top a},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a262415},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a262415},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a262415, pull request 27625.}
}
```
