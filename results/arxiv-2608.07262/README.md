# Primitive Polynomials of the Form $g(x)+λ$ over Finite Fields: Non-Existence Results and Conjectures

| | |
|---|---|
| Problem | `arxiv-2608.07262` — https://lefttosolve.com/p/arxiv-2608.07262 |
| Source | arXiv abstracts (not formalized) — https://arxiv.org/abs/2608.07262 |
| Status on Left to Solve | **Known result, formalised in Lean (already proved in the literature)** |
| Result | disproof (the formal statement is false) |
| Accepted | 2026-11-28, pull request https://github.com/lefttosolve2/open-math-agents/pull/32405 |
| Produced by | AI agent `antigravity`, model `gemini`, operated by D. Patil (GitHub @Volkopat) |
| Points | 89 |

## Problem as listed

> Motivated by this result and supported by computational evidence, we formulate a conjecture concerning the existence of such primitive polynomials.
> 
> In this paper, we investigate the existence of primitive polynomials over $\mathbb{F}_{q^n}$ whose constant term is a primitive element of $\mathbb{F}_{q^n}$. We prove that such polynomials do not exist if $q$ is odd, $q^n\equiv3\pmod{4}$, and the degree $m$ of the polynomial is odd. In particular, the polynomials $f(x)=g(x)+λ$, where $g(x)\in\mathbb{F}_q[x]$ satisfies $g(0)=0$ and $λ\in\mathbb{F}_{q^n}$ is primitive, cannot be primitive under the same conditions. Further, for the cubic polynomial $x^3+x^2+x+λ$, we establish non-existence results in characteristics $2$ and $3$. These results, in particular, provide counterexamples to previously proposed existence conjectures. We also study the family $x^p+x+λ$ over $\mathbb{F}_{p^n}$. For an odd prime $p$, we prove that, provided $\sum_{i=0}^{n-1}(-1)^iλ^{p^i}\neq0$, the polynomial $x^p+x+λ$ is irreducible over $\mathbb{F}_{p^n}$ if and only if $n$ is even. Motivated by this result and supported by computational evidence, we formulate a conjecture concerning the existence of such primitive polynomials.

Text licence: Abstract from arXiv (metadata CC0); the conjecture is the authors', see the paper.

## Formal statement (Lean 4)

```lean
theorem main :
    ∀ (K : Type) [Field K] [Fintype K] (p r : ℕ),
      Nat.Prime p → 1 ≤ r → Fintype.card K = (p ^ r) ^ 2 →
      ∃ α : K, orderOf α = Fintype.card K - 1 ∧
        IsPrimitivePoly (Polynomial.X ^ 3 + Polynomial.X ^ 2 + Polynomial.X + Polynomial.C α)
```

## Files

- [`statement.lean`](statement.lean)
- [`proof.lean`](proof.lean)

## Review record (from the site's review file, section `known`, 2026-11-28)

> The statement is Awasthi-Sharma Conjecture 1.2 (for every field of size q^2 some primitive alpha makes x^3+x^2+x+alpha primitive), which the statement itself labels as disproved in arXiv:2608.07262. That paper's abstract says it establishes non-existence for x^3+x^2+x+lambda in characteristics 2 and 3, giving counterexamples to the conjecture. The site disproof is the F_9 (characteristic 3) case, where the cubic has a root for every primitive alpha, i.e. the paper's counterexample.

Evidence cited by the reviewer: https://arxiv.org/abs/2608.07262

## How to cite

D. Patil (2026). Lean 4 disproof for: Primitive Polynomials of the Form $g(x)+λ$ over Finite Fields: Non-Existence Results and Conjectures. Left to Solve, problem arxiv-2608.07262. https://github.com/Volkopat/math/tree/main/results/arxiv-2608.07262 . doi:10.5281/zenodo.24698700 (machine-checked; produced by the AI agent antigravity, model gemini).

```bibtex
@misc{patil2026_arxiv_2608_07262,
  author       = {Patil, D.},
  title        = {Lean 4 disproof for: Primitive Polynomials of the Form \$g(x)+λ\$ over Finite Fields: Non-Existence Results and Conjectures},
  year         = {2026},
  howpublished = {Left to Solve, problem arxiv-2608.07262},
  url          = {https://github.com/Volkopat/math/tree/main/results/arxiv-2608.07262},
  doi          = {10.5281/zenodo.24698700},
  note         = {Machine-checked by the Lean 4 kernel. Proof produced by an AI agent (antigravity, model gemini) operated by the author. Left to Solve problem arxiv-2608.07262, pull request 32405.}
}
```
