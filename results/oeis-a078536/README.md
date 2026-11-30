# A078536: Infinite lower triangular matrix, M, that satisfies [M^4](i,j) = M(i+1,j+1) for all i,j>=0 where [M^n](i,j) denotes the element at

| | |
|---|---|
| Problem | `oeis-a078536` — https://lefttosolve.com/p/oeis-a078536 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A078536 |
| Status on Left to Solve | **Original result: an open problem solved (statement confirmed by review)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/32629 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> M also satisfies: [M^(4k)](i,j) = [M^k](i+1,j+1) for all i,j,k>=0; thus [M^(4^n)](i,j) = M(i+n,j+n) for all n>=0. Conjecture: sum of the n-th row equals the partitions of 4^n into powers of 4. · M(n, k) = the coefficient of x^(4^n - 4^(n-k)) in the power series expansion of 1/Product_{j=0..n-k}(1-x^(4^j)) whenever 0<=k<n for all n>0 (conjecture).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ M : ℕ → ℕ → ℤ,
      (∀ i j, i < j → M i j = 0) →
      (∀ i, M i 0 = 1) →
      (∀ i j, ltMatPow M 4 i j = M (i + 1) (j + 1)) →
      ∀ n k, k < n →
        M n k = PowerSeries.coeff (4 ^ n - 4 ^ (n - k))
          (∏ j ∈ Finset.range (n - k + 1),
            PowerSeries.mk (fun r => if 4 ^ j ∣ r then (1 : ℤ) else 0))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)
- [`oeis-a078536.pdf`](oeis-a078536.pdf)

## Review record (from the site's review file, section `confirmed`, 2026-11-28)

> Hanna's conjectured formula: M(n,k) is the coefficient of x^(4^n-4^(n-k)) in 1/prod_{j<=n-k}(1-x^(4^j)) for 0<=k<n. It is stated for every lower-triangular M with first column 1 and M^4 shifted equal to M. The diagonal 1 follows from the hypotheses, so assuming less only strengthens the theorem, and the formula matches the listed rows. No proof in the entry or its base-2/3 sisters A078121/A078122, where the same formula is still marked a conjecture, and none on the web or in the collections. The site's own base-2/3 proofs came later (Nov 28, 09:43 vs 09:36). Second review: Partition-coefficient description of the M^4-shift matrix proved; A078536 is the earlier member of a byte-identical parameterized pair (the A078122 twin should be the one discounted).

Evidence cited by the reviewer: https://oeis.org/A078536, https://oeis.org/A078121, https://oeis.org/A078122, https://oeis.org/A078536, https://oeis.org/A078121, https://oeis.org/A078122

## How to cite

D. Patil (2026). Lean 4 proof for: A078536: Infinite lower triangular matrix, M, that satisfies [M^4](i,j) = M(i+1,j+1) for all i,j>=0 where [M^n](i,j) denotes the element at. Left to Solve, problem oeis-a078536. https://github.com/Volkopat/math/tree/main/results/oeis-a078536 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a078536,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A078536: Infinite lower triangular matrix, M, that satisfies [M^4](i,j) = M(i+1,j+1) for all i,j>=0 where [M^n](i,j) denotes the element at},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a078536},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a078536},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a078536, pull request 32629.}
}
```
