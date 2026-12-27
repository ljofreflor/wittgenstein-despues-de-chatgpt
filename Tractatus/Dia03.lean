import Tractatus.Dia01

namespace Tractatus.Dia03
open Tractatus.Dia01

-- Solo se comparan las preguntas que el registro admite.
def CoincidenEn {H : Type} (registro : H → Prop) (u v : Mundo H) :=
  ∀ h, registro h → u h = v h

theorem registroCompleto {H : Type} (registro : H → Prop) (u v : Mundo H)
    (total : ∀ h, registro h) (acuerdo : CoincidenEn registro u v) : u = v :=
  mismosHechos u v (fun h => acuerdo h (total h))

-- Si se omite una coordenada y todas las valuaciones son admisibles,
-- dos mundos iguales en lo registrado pueden diferir justo allí.
theorem datoOmitido {H : Type} [DecidableEq H] (registro : H → Prop)
    (x : H) (omitido : ¬ registro x) :
    ∃ u v : Mundo H, CoincidenEn registro u v ∧ u x ≠ v x := by
  refine ⟨fun _ => false, fun h => decide (h = x), ?_, ?_⟩
  · intro h presente
    have distinto : h ≠ x := fun e => omitido (e ▸ presente)
    simp [distinto]
  · simp

end Tractatus.Dia03
