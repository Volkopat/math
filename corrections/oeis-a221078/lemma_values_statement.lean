import Mathlib

namespace OMA.S_oeis_a221078

/-- The formal power series `tan(x) = sin(x) / cos(x)` over `ℚ` (`cos` has constant term `1`, so it is invertible). -/
noncomputable def tanSeries : PowerSeries ℚ :=
  PowerSeries.sin ℚ * (PowerSeries.cos ℚ)⁻¹

/-- OEIS A221078 (https://oeis.org/A221078), offset 0: e.g.f. `Sum_{n>=0} tan(n*x)^n`.

`egfCoeff n` is the coefficient of `x^n` in the formal power series `Sum_{m>=0} tan(m*x)^m` over `ℚ`.
Here `tan(m*x)` is `PowerSeries.rescale m tanSeries`. For `m >= 1` the series `tan(m*x)^m` starts at `x^m`, so only
the terms with `m <= n` contribute to the coefficient of `x^n`; the term `m = 0` is the constant `1`. -/
noncomputable def egfCoeff (n : ℕ) : ℚ :=
  ∑ m ∈ Finset.range (n + 1),
    PowerSeries.coeff n ((PowerSeries.rescale (m : ℚ) tanSeries) ^ m)

/-- `a` is the sequence A221078: `a(n) = n! * [x^n] Sum_{m>=0} tan(m*x)^m`
(the integer sequence `1, 1, 8, 164, 6400, 404176, ...`). -/
def IsA221078 (a : ℕ → ℤ) : Prop :=
  ∀ n : ℕ, (a n : ℚ) = (n.factorial : ℚ) * egfCoeff n

/-- `T` is a period of the sequence `a(n) mod p`, `n >= 1`: `T >= 1` and `a(n + T) == a(n) (mod p)` for all `n >= 1`.
The sequence `a(n) mod p`, `n >= 1`, is purely periodic exactly when such a `T` exists. -/
def IsPeriodMod (a : ℕ → ℤ) (p T : ℕ) : Prop :=
  0 < T ∧ ∀ n : ℕ, 1 ≤ n → a (n + T) ≡ a n [ZMOD p]

/-- LEMMA (facts about the sequence used in the disproof of the printed claim; not the claim itself).
(1) An integer sequence with the e.g.f. `Sum_{n>=0} tan(n*x)^n` exists, so the hypothesis `IsA221078 a` is
satisfiable.
(2) Its first terms are those of the OEIS entry: `1, 1, 8, 164, 6400, 404176`.
(3) `a(n)` is even for every `n >= 2`. Together with `a(1) = 1` this shows that `a(n) mod 2`, `n >= 1`, is
`1, 0, 0, 0, ...`, which is not purely periodic. -/
theorem main :
    (∃ a : ℕ → ℤ, IsA221078 a) ∧
    ∀ a : ℕ → ℤ, IsA221078 a →
      (a 0 = 1 ∧ a 1 = 1 ∧ a 2 = 8 ∧ a 3 = 164 ∧ a 4 = 6400 ∧ a 5 = 404176) ∧
      (∀ n : ℕ, 2 ≤ n → Even (a n)) := by sorry

end OMA.S_oeis_a221078
