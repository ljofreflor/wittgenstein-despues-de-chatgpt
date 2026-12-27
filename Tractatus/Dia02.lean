namespace Tractatus.Dia02

inductive Objeto where
  | taza | escritorio

structure Escena where
  inventario : List Objeto
  tazaSobreEscritorio : Bool

def escena (encima : Bool) : Escena := ⟨[.taza, .escritorio], encima⟩

theorem mismoInventario :
    (escena true).inventario = (escena false).inventario ∧
    escena true ≠ escena false := by
  constructor
  · rfl
  · intro iguales
    have absurdo : true = false := congrArg Escena.tazaSobreEscritorio iguales
    cases absurdo

end Tractatus.Dia02
