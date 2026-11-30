# A127068: Let d(m, 0) = 1, d(m, 1) = m, and d(m, k) = (m - k + 1)*d(m+1, k-1) - (k-1)*(m+1) d(m+2, k-2). Sequence gives d(3,n).

| | |
|---|---|
| Problem | `oeis-a127068` — https://lefttosolve.com/p/oeis-a127068 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A127068 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/24502 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> From Peter Bala, Feb 15 2022: Conjectures: a(2*n) = (-1)^(n+1)*(n + 1)*(2*n - 1)*(2*n)!. a(2*n+1) = - 2*(2*n + 3)*(3*n - 2)*a(2*n-1) - 4*(n - 1)*(2*n + 3)*(4*n^2 - 1)*a(2*n-3) with a(1) = 3 and a(3) = -30.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ n : ℕ,
      a127068 (2 * n) =
        (-1 : ℤ) ^ (n + 1) * ((n + 1 : ℕ) : ℤ) * (2 * (n : ℤ) - 1) * (((2 * n).factorial : ℕ) : ℤ)) ∧
    a127068 1 = 3 ∧
    a127068 3 = -30 ∧
    (∀ n : ℕ, 2 ≤ n →
      a127068 (2 * n + 1) =
        -2 * (2 * (n : ℤ) + 3) * (3 * (n : ℤ) - 2) * a127068 (2 * n - 1) -
          4 * ((n : ℤ) - 1) * (2 * (n : ℤ) + 3) * (4 * (n : ℤ) ^ 2 - 1) * a127068 (2 * n - 3))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a127068.pdf`](oeis-a127068.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Bala's 2022 conjectures are stated faithfully, with the array recurrence transcribed correctly in Z: the even terms a(2n) = (-1)^(n+1)(n+1)(2n-1)(2n)!, plus the order-2 recurrence for odd terms with a(1)=3, a(3)=-30 (n>=2). Both checked for n<40. The related e.g.f. in A127080 belongs to a differently normalised array, whose link to d(3,2k) is not stated anywhere, and it is unproved, so the result is not immediate from the OEIS. The proof is a substantial power-series argument; no prior proof found. Second review: Faithful and true. Bala's closed form and recurrence follow from the defining two-parameter recurrence; routine recurrence identity.

Evidence cited by the reviewer: https://oeis.org/A127068, https://oeis.org/A105937, https://oeis.org/A127080, https://oeis.org/A127068

## How to cite

D. Patil (2026). Lean 4 proof for: A127068: Let d(m, 0) = 1, d(m, 1) = m, and d(m, k) = (m - k + 1)*d(m+1, k-1) - (k-1)*(m+1) d(m+2, k-2). Sequence gives d(3,n).. Left to Solve, problem oeis-a127068. https://github.com/Volkopat/math/tree/main/results/oeis-a127068 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a127068,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A127068: Let d(m, 0) = 1, d(m, 1) = m, and d(m, k) = (m - k + 1)*d(m+1, k-1) - (k-1)*(m+1) d(m+2, k-2). Sequence gives d(3,n).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a127068},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a127068},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a127068, pull request 24502.}
}
```
