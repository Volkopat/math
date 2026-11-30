import Mathlib

namespace OMA.S_oeis_a202438

/-- LEMMA (one half of the corrected statement, not the whole claim): the mod 7 conjecture of OEIS A202438.

OEIS A202438 (https://oeis.org/A202438), offset 0:
G.f.: `A(x) = ( Sum_{n>=0} 9^n*(2*n+1) * (-x)^(n*(n+1)/2) )^(-1/3)`.
Conjecture (Peter Bala, Feb 26 2021), second half: `a(7*n+5) == 0 (mod 7)`.
This is the statement that is on the site today; it omits the first half, `a(25*n+24) == 0 (mod 25)`. -/
theorem main :
    ∀ a : ℕ → ℤ,
      (let A : PowerSeries ℤ := PowerSeries.mk a
       let B : PowerSeries ℤ :=
         PowerSeries.mk (fun m =>
           ∑ n ∈ Finset.range (m + 1),
             if n * (n + 1) / 2 = m then
               (9 : ℤ) ^ n * (2 * (n : ℤ) + 1) * (-1 : ℤ) ^ m
             else 0)
       A ^ 3 * B = 1) →
      ∀ n : ℕ, (7 : ℤ) ∣ a (7 * n + 5) := by sorry

end OMA.S_oeis_a202438
