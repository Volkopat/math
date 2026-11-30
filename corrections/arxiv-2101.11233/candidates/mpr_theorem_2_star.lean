import Mathlib

/-!
# CANDIDATE ONLY. This is NOT the whole claim listed for arxiv-2101.11233.

It is the proved half of the listed sentence (the conjectured bound is verified for the star): Theorem 2
of E. Mohr, J. Pardey, D. Rautenbach, *Zero-sum copies of spanning forests in zero-sum complete graphs*,
https://arxiv.org/abs/2101.11233:

  If `c : E(K_n) -> {-1, 1}` is a zero-sum labeling of `K_n` and `n >= 2`, then there is an isomorphic
  copy `T` of `K_{1,n-1}` in `K_n` with `|c(E(T))| <= n/2 - 1 = (Δ(K_{1,n-1}) - 1)/2`.

The copies of the spanning star `K_{1,n-1}` in `K_n` are the stars centred at a vertex `u`, with edge set
`{uv : v ≠ u}`; so the statement asks for a vertex `u` with `|sum over v ≠ u of c(uv)| <= n/2 - 1`.
No Lean proof was attempted.

Encoding: `K_n` is the complete graph on `Fin n`, `c` is a map on `Sym2 (Fin n)` whose values on the
edges are 1 or -1 and sum to 0. For `n = 2, 3` there is no zero-sum labeling and the claim is vacuous.
-/

namespace OMA.S_arxiv_2101_11233

open SimpleGraph

theorem main :
    ∀ (n : ℕ), 2 ≤ n →
    ∀ (c : Sym2 (Fin n) → ℤ),
      (∀ e ∈ (⊤ : SimpleGraph (Fin n)).edgeFinset, c e = 1 ∨ c e = -1) →
      (∑ e ∈ (⊤ : SimpleGraph (Fin n)).edgeFinset, c e) = 0 →
      ∃ u : Fin n,
        (|(∑ v ∈ Finset.univ.erase u, c s(u, v) : ℤ)| : ℝ) ≤ (n : ℝ) / 2 - 1 := by sorry

end OMA.S_arxiv_2101_11233
