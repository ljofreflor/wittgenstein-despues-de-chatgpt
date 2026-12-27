namespace Tractatus.Dia04

-- Nada registrado, o un valor explícito. La fuente se supone fiable.
def Compatible (dato : Option Bool) (real : Bool) : Prop :=
  dato = none ∨ dato = some real

theorem silencio :
    Compatible none true ∧ Compatible none false :=
  ⟨Or.inl rfl, Or.inl rfl⟩

theorem negacionRegistrada (real : Bool)
    (h : Compatible (some false) real) : real = false := by
  cases h with
  | inl imposible => cases imposible
  | inr valor => exact (Option.some.inj valor).symm

end Tractatus.Dia04
