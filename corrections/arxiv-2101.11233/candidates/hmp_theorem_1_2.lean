import Mathlib

/-!
# CANDIDATE ONLY. This is NOT the claim listed for arxiv-2101.11233.

It is Theorem 1.2 of L. Hollom, A. Mond, J. Portier, *Almost colour-balanced spanning forests in complete
graphs*, https://arxiv.org/abs/2410.06148 (v1, 8 Oct 2024), the result that settles Conjecture 3 of
Mohr, Pardey and Rautenbach (arXiv 2101.11233) up to an additive constant:

  Let `F` be an `n`-vertex forest with maximum degree `Δ`, and let `c : E(K_n) -> {-1, +1}` be a balanced
  colouring of the edges of `K_n`. Then there exists a copy `F'` of `F` in `K_n` such that
  `|c(F')| <= Δ/2 + 18`.

Conjecture 3 itself asks for `(Δ - 1)/2` and is false as printed (see NOTES.md). This statement is a
theorem of the literature with a long proof; no Lean proof was attempted.

Encoding, the same as in the statement on main: `K_n` is the complete graph on `Fin n`, `c` is a map on
`Sym2 (Fin n)` whose values on the edges are 1 or -1 and sum to 0, `F` is any acyclic graph on `Fin n`,
and a copy of `F` is a graph `F'` on `Fin n` isomorphic to `F`.
-/

namespace OMA.S_arxiv_2101_11233

open SimpleGraph

theorem main :
    ∀ (n : ℕ) (c : Sym2 (Fin n) → ℤ),
      (∀ e ∈ (⊤ : SimpleGraph (Fin n)).edgeFinset, c e = 1 ∨ c e = -1) →
      (∑ e ∈ (⊤ : SimpleGraph (Fin n)).edgeFinset, c e) = 0 →
    ∀ (F : SimpleGraph (Fin n)) [DecidableRel F.Adj],
      F.IsAcyclic →
      ∃ (F' : SimpleGraph (Fin n)) (_ : DecidableRel F'.Adj),
        Nonempty (F ≃g F') ∧
        (|(∑ e ∈ F'.edgeFinset, c e : ℤ)| : ℝ) ≤ (F.maxDegree : ℝ) / 2 + 18 := by sorry

end OMA.S_arxiv_2101_11233
