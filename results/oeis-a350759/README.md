# A350759: a(n) = Sum_{k=0..n} (-1)^k*A345652(k)*Stirling1(n, k).

| | |
|---|---|
| Problem | `oeis-a350759` — https://lefttosolve.com/p/oeis-a350759 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A350759 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/24162 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 45 |

## Problem as listed

> Conjectures: For all p prime, (a(p) + a(p+1) - 2) == 0 (mod p),

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ p : ℕ, p.Prime → a p + a (p + 1) - 2 ≡ 0 [ZMOD (p : ℤ)]
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> the-omega-institute/trureturing proves both of Tebni's prime congruences, a(p)+a(p+1)-2 == 0 (mod p) and a(p+1) == 1 (mod p(p+1)), in Lean, from the e.g.f. exp(-1+(1+x)(1-log(1+x))). The file is D5/S3/Arith/Congruence/TebniA350759PrimeCongruences.lean, first committed 2026-10-29; the site proof merged on 2026-11-28. The site statement (the Stirling-sum definition, first congruence only) is equivalent via the entry's formulas.

Evidence cited by the reviewer: https://oeis.org/A350759, https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Arith/Congruence/TebniA350759PrimeCongruences.lean

## How to cite

D. Patil (2026). Lean 4 proof for: A350759: a(n) = Sum_{k=0..n} (-1)^k*A345652(k)*Stirling1(n, k).. Left to Solve, problem oeis-a350759. https://github.com/Volkopat/math/tree/main/results/oeis-a350759 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a350759,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A350759: a(n) = Sum\_(k=0..n) (-1)^k*A345652(k)*Stirling1(n, k).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a350759},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a350759},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a350759, pull request 24162.}
}
```
