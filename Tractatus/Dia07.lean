import Tractatus.Dia01

namespace Tractatus.Dia07
open Tractatus.Dia01

def cambiar {H : Type} [DecidableEq H] (u : Mundo H) (x : H) : Mundo H :=
  fun y => if y = x then !(u y) else u y

theorem cambioLocal {H : Type} [DecidableEq H] (u : Mundo H) (x : H) :
    cambiar u x x ≠ u x ∧ ∀ y, y ≠ x → cambiar u x y = u y := by
  constructor
  · cases hx : u x <;> simp [cambiar, hx]
  · intro y distinto
    simp [cambiar, distinto]

-- Contraejemplo si las dos coordenadas deben coincidir.
theorem restriccion (u : Mundo Bool) (h : u true = u false) :
    cambiar u true true ≠ cambiar u true false := by
  rw [(cambioLocal u true).2 false (by decide), ← h]
  exact (cambioLocal u true).1

end Tractatus.Dia07
