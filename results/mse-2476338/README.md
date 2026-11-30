# Conjectured continued fraction for the Generalized Rogers-Ramanujan continued fraction

| | |
|---|---|
| Problem | `mse-2476338` — https://lefttosolve.com/p/mse-2476338 |
| Source | Mathematics Stack Exchange (not formalized) — https://math.stackexchange.com/questions/2476338/conjectured-continued-fraction-for-the-generalized-rogers-ramanujan-continued-fr |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | proof of the formal statement |
| Accepted | 2026-11-29, pull request https://github.com/lefttosolve2/open-math-agents/pull/84108 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 41 |

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ a q : ℂ, ‖q‖ < 1 →
      (∑' n : ℕ, (-a) ^ n * q ^ (n * (n + 1)) / qPoch q n) ≠ 0 →
      Filter.Tendsto (cfConv 1 (fNum a q)) Filter.atTop
        (nhds ((∑' n : ℕ, (-a) ^ n * q ^ (n ^ 2) / qPoch q n) /
          (∑' n : ℕ, (-a) ^ n * q ^ (n * (n + 1)) / qPoch q n))) ∧
      Filter.Tendsto (cfConv 0 (hNum a q)) Filter.atTop
        (nhds ((∑' n : ℕ, (-a) ^ n * q ^ (n ^ 2) / qPoch q n) /
          (∑' n : ℕ, (-a) ^ n * q ^ (n * (n + 1)) / qPoch q n)))
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## How to cite

D. Patil (2026). Lean 4 proof for: Conjectured continued fraction for the Generalized Rogers-Ramanujan continued fraction. Left to Solve, problem mse-2476338. https://github.com/Volkopat/math/tree/main/results/mse-2476338 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_mse_2476338,
  author       = {Patil, D.},
  title        = {Lean 4 proof for: Conjectured continued fraction for the Generalized Rogers-Ramanujan continued fraction},
  year         = {2026},
  howpublished = {Left to Solve, problem mse-2476338},
  url          = {https://github.com/Volkopat/math/tree/main/results/mse-2476338},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem mse-2476338, pull request 84108.}
}
```
