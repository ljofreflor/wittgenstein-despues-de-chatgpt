namespace Tractatus.Dia10

-- Una plaza posible en una configuración no obliga a ocuparla de hecho.
theorem posibleSinActual :
    ∃ posible actual : Unit → Prop,
      (∀ p, actual p → posible p) ∧ (∀ p, posible p) ∧ ¬ ∃ p, actual p := by
  refine ⟨fun _ => True, fun _ => False, fun _ _ => trivial, fun _ => trivial, ?_⟩
  rintro ⟨_, absurdo⟩
  exact absurdo

theorem alicia {Persona : Type} (ve : Persona → Prop) :
    (¬ ∃ p, ve p) ↔ ∀ p, ¬ ve p := by
  constructor
  · intro nadie p visto
    exact nadie ⟨p, visto⟩
  · rintro ninguno ⟨p, visto⟩
    exact ninguno p visto

end Tractatus.Dia10
