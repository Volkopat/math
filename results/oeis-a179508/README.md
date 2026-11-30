# A179508: a(n) is the unique integer such that Sum_{k=0..p-1} b(k)/(-n)^k == a(n) (mod p) for any prime p not dividing n, where b(0), b(1),

| | |
|---|---|
| Problem | `oeis-a179508` — https://lefttosolve.com/p/oeis-a179508 |
| Source | OEIS conjectures (not formalized) — https://oeis.org/A179508 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/33374 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 30 |

## Problem as listed

> On July 17, 2010 Zhi-Wei Sun conjectured that a(n) exists for every n=1,2,3,... He noted that a(1)=2 since Sum_{k=0..p-1} (-1)^k * b(k) == b(p) (mod p), and conjectured that a(2)=1, a(3)=2, a(4)=-1, a(5)=10, a(6)=-43, a(7)=266, a(8)=-1853, a(9)=14834, a(10)=-133495. It seems that (-1)^(n-1)*a(n) > 0 for all n=3,4,5,...

Text licence: Text: OEIS Foundation, CC BY-SA 4.0.

## Formal statement (Lean 4)

```lean
theorem main :
    (∀ n : ℕ, 1 ≤ n → ∃! x : ℤ, SatisfiesCongruence n x) ∧
    (SatisfiesCongruence 1 2 ∧ SatisfiesCongruence 2 1 ∧ SatisfiesCongruence 3 2 ∧
     SatisfiesCongruence 4 (-1) ∧ SatisfiesCongruence 5 10 ∧ SatisfiesCongruence 6 (-43) ∧
     SatisfiesCongruence 7 266 ∧ SatisfiesCongruence 8 (-1853) ∧
     SatisfiesCongruence 9 14834 ∧ SatisfiesCongruence 10 (-133495)) ∧
    (∀ n : ℕ, 3 ≤ n → ∀ x : ℤ, SatisfiesCongruence n x → 0 < (-1 : ℤ) ^ (n - 1) * x)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: A179508: a(n) is the unique integer such that Sum_{k=0..p-1} b(k)/(-n)^k == a(n) (mod p) for any prime p not dividing n, where b(0), b(1),. Left to Solve, problem oeis-a179508. https://github.com/Volkopat/math/tree/main/results/oeis-a179508 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_oeis_a179508,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: A179508: a(n) is the unique integer such that Sum\_(k=0..p-1) b(k)/(-n)^k == a(n) (mod p) for any prime p not dividing n, where b(0), b(1),},
  year         = {2026},
  howpublished = {Left to Solve, problem oeis-a179508},
  url          = {https://github.com/Volkopat/math/tree/main/results/oeis-a179508},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem oeis-a179508, pull request 33374.}
}
```
