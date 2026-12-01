# A007223: Number of distinct perforation patterns for deriving (v,b) = (n+2,n) punctured convolutional codes from (2,1).

| | |
|---|---|
| Problem | `oeis-a007223` — https://lefttosolve.com/p/oeis-a007223 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A007223 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/82768 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> Conjecture: Expansion of [A(x)^2 + A(x^2)]/2, where A(x) = A000108(x) - 1. · From Petros Hadjicostas, Jul 27 2020: The number of perforation patterns to derive high-rate convolutional code (v,b) (written as R = b/v) from a given low-rate convolutional code (v0, 1) (written as R = 1/v0) is (1/b)*Sum{k|gcd(v,b)} phi(k)*binomial(v0*b/k, v/k). According to Pab Ter's Maple code, this is the coefficient of z^v in the polynomial (1/b)*Sum{k|b} phi(k)*(1 + z^k)^(v0*b/k). Here (v,b) = (n+2,n) and (v0,1) = (2,1), so a(n) = (1/n)*Sum{k|gcd(n+2,n)} phi(k)*binomial(2*n/k, (n+2)/k). This simplifies to a(n) = (1/n)*(binomial(2*n, n+2) + [(n mod 2) == 0]*binomial(n, (n/2) + 1)). It follows from my comments in A275206 that R. J. Mathar_'s conjecture is correct and that a(n) = (-2*c(n) + c(n+1) + [(n mod 2) == 0]*c(n/2))/2 for n >= 1, where c = A000108.

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n : ℕ, 1 ≤ n → a007223 n = catalanConj n
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-12-01)

> Night review: Not open: the OEIS entry A007223 itself records the resolution: 'It follows from my comments in A275206 that R. J. Mathar's conjecture is correct'; 137-line proof.

Evidence cited by the reviewer: https://oeis.org/A007223

## How to cite

D. Patil (2026). Lean 4 proof for: A007223: Number of distinct perforation patterns for deriving (v,b) = (n+2,n) punctured convolutional codes from (2,1).. Left to Solve, problem oeis-a007223. https://github.com/Volkopat/math/tree/main/results/oeis-a007223 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a007223,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A007223: Number of distinct perforation patterns for deriving (v,b) = (n+2,n) punctured convolutional codes from (2,1).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a007223},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a007223},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a007223, pull request 82768.}
}
```
