# A087659: a(n) = hypergeom([ -n, (n+4)/2, (n+5)/2], [3, 2], -4).

| | |
|---|---|
| Problem | `oeis-a087659` — https://lefttosolve.com/p/oeis-a087659 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A087659 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/34108 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> From Bill Gosper, Feb 04 2004: A few weeks ago I conjectured that 2 binomial(n,i) (n+2i+3)! / ((i+1)!(i+2)!(n+3)!) is always an integer (summed on i, this gives the current sequence). This is the special case C(3,i,n-i) of C(m,k,n) := (n+k)!(n+m)!/(n!(n+m+k)!) * Product_{j=1..k} (j - 1)! (n + j m + m)!/((m + j - 1)! (n + j m)!) which I also conjecture integral. · From Alec Mihailovs, Feb 04 2004: These conjectures are true. Consider the partition p(m,k,n)=(n+m,m,...,m) of n+m*(k+1), where m is repeated k times. It is easy to see that C(m,k,n) equals the dimension of the irreducible representation of S(n+m*(k+1)) corresponding to p(m,k,n) calculated using hook length formula. Another formula for C(m,k,n) is ((n+mk+m)!/n!) * Product{i=0..m-1} i!/((k+i)!(n+k+i+1)!).

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ n i : ℕ, i ≤ n →
      ((i + 1).factorial * (i + 2).factorial * (n + 3).factorial) ∣
        (2 * Nat.choose n i * (n + 2 * i + 3).factorial)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-12-01)

> Night review: Not open: the OEIS entry A087659 itself records the resolution: 'These conjectures are true' with a representation-theoretic proof in the entry; 223-line proof.

Evidence cited by the reviewer: https://oeis.org/A087659

## How to cite

D. Patil (2026). Lean 4 proof for: A087659: a(n) = hypergeom([ -n, (n+4)/2, (n+5)/2], [3, 2], -4).. Left to Solve, problem oeis-a087659. https://github.com/Volkopat/math/tree/main/results/oeis-a087659 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a087659,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A087659: a(n) = hypergeom([ -n, (n+4)/2, (n+5)/2], [3, 2], -4).},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a087659},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a087659},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a087659, pull request 34108.}
}
```
