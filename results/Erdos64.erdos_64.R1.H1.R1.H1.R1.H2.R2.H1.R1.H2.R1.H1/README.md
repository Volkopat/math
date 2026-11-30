# Step H1 of Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2

| | |
|---|---|
| Problem | `Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1` — https://lefttosolve.com/p/Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1 |
| Status on Left to Solve | **Step: one hypothesis of a reduction of a larger problem** |
| Result | proof of the formal statement |
| Accepted | 2026-11-27, pull request https://github.com/lefttosolve2/open-math-agents/pull/12281 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 1 |

## Problem as listed

> ∀ (B : Type) [AddCommGroup B] [Finite B] (a b : B),
>     a ≠ 0 → b ≠ 0 → a ≠ b → AddSubgroup.closure ({a,b} : Set B) = ⊤ →
>     ∀ (V : Type) [AddCommGroup V] (w : B → Fin 3 → V),
>     let G := SimpleGraph.fromRel fun l r : Bool × B × V =>
>       ∃ (i : B) (k : Fin 3) (g : V),
>         l = (false,i,g) ∧ r = (true,i + (![0,a,b] : Fin 3 → B) k,g + w i k)
>     cycleGraph 4 ⊑ G ∨ cycleGraph 8 ⊑ G ∨ cycleGraph 16 ⊑ G ∨ cycleGraph 32 ⊑ G

## Files

- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Step H1 of Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2. Left to Solve, problem Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1. https://github.com/Volkopat/math/tree/main/results/Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_erdos64_erdos_64_r1_h1_r1_h1_r1_h2_r2_h1_r1_h2_r1_h1,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Step H1 of Erdos64.erdos\_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2},
  year         = {2026},
  howpublished = {Left to Solve, problem Erdos64.erdos\_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1},
  url          = {https://github.com/Volkopat/math/tree/main/results/Erdos64.erdos_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem Erdos64.erdos\_64.R1.H1.R1.H1.R1.H2.R2.H1.R1.H2.R1.H1, pull request 12281.}
}
```
