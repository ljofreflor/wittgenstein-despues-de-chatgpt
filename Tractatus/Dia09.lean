namespace Tractatus.Dia09

-- Dos índices, uno por lector y otro por libro.
theorem dosIndices {L B : Type} (debe : L → B → Prop) (prestadoA : B → L → Prop)
    (completo : ∀ l b, debe l b → prestadoA b l)
    (fiel : ∀ b l, prestadoA b l → debe l b) (l : L) (b : B) :
    debe l b ↔ prestadoA b l :=
  ⟨completo l b, fiel b l⟩

-- Intercambiar los argumentos del mismo predicado sería otra afirmación.
theorem noSimetria : ¬ (∀ a b : Nat, a < b → b < a) :=
  fun h => Nat.not_lt_of_ge (by decide : 0 ≤ 1) (h 0 1 (by decide))

end Tractatus.Dia09
