namespace Tractatus.Dia06

-- Cada Bool representa la verdad de una afirmación elemental.
def Informe : List Bool → Prop
  | [] => True
  | b :: resto => b = true ∧ Informe resto

theorem porPartes (xs : List Bool) :
    Informe xs ↔ ∀ b ∈ xs, b = true := by
  induction xs with
  | nil => simp [Informe]
  | cons b xs ih => simp [Informe, ih]

end Tractatus.Dia06
