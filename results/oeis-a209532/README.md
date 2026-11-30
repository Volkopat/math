# A209532: Half the number of (n+1) X 7 0..2 arrays with every 2 X 2 subblock having exactly two distinct clockwise edge differences.

| | |
|---|---|
| Problem | `oeis-a209532` — https://lefttosolve.com/p/oeis-a209532 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A209532 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/30169 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures from Colin Barker, Jul 11 2018: G.f.: x*(129 + 1408*x - 1664*x^2) / ((1 - x)*(1 - 128*x^2)). a(n) = 3*2^((7*n)/2 + 2) + 1 for n even. a(n) = 2^((7*n)/2 + 7/2) + 1 for n odd.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (1 - PowerSeries.X) * (1 - 128 * PowerSeries.X ^ 2) *
      PowerSeries.mk (fun n => if n = 0 then (0 : ℤ) else (A209532 n : ℤ)) =
      PowerSeries.X * (129 + 1408 * PowerSeries.X - 1664 * PowerSeries.X ^ 2) ∧
    (∀ n : ℕ, 1 ≤ n →
      if Even n then A209532 n = 3 * 2 ^ ((7 * n) / 2 + 2) + 1
      else A209532 n = 2 ^ ((7 * (n + 1)) / 2) + 1)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> Statement (Barker's g.f. and parity closed forms for column 6 of A209534) is faithful. Sela Fried, 'On Sequence A209534' (2026, linked from the parent table, formula added Mar 10 2026) proves T(n,k) = 2^((k+1)(n+1)/2)+1 or 3*2^(((k+1)(n+1)-3)/2)+1 for the whole table, which for k=6 gives exactly Barker's closed forms and hence the g.f., months before the site proof.

Evidence cited by the reviewer: https://oeis.org/A209534, https://oeis.org/A209534/a209534.pdf

## How to cite

D. Patil (2026). Lean 4 proof for: A209532: Half the number of (n+1) X 7 0..2 arrays with every 2 X 2 subblock having exactly two distinct clockwise edge differences.. Left to Solve, problem oeis-a209532. https://github.com/Volkopat/math/tree/main/results/oeis-a209532 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a209532,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A209532: Half the number of (n+1) X 7 0..2 arrays with every 2 X 2 subblock having exactly two distinct clockwise edge differences.},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a209532},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a209532},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a209532, pull request 30169.}
}
```
