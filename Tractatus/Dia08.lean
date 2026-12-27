namespace Tractatus.Dia08

-- Existencia de un testigo en un lugar y un instante fijados.
def Ocurre {E : Type} (vigente describe : E → Prop) : Prop :=
  ∃ e, vigente e ∧ describe e

theorem sinTestigo {E : Type} (vigente describe : E → Prop) :
    ¬ Ocurre vigente describe ↔ ∀ e, vigente e → ¬ describe e := by
  constructor
  · intro h e v d
    exact h ⟨e, v, d⟩
  · rintro h ⟨e, v, d⟩
    exact h e v d

end Tractatus.Dia08
