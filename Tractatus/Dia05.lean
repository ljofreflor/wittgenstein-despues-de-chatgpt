namespace Tractatus.Dia05

-- La observación puede ser un registro o incluso la ley completa de los textos.
def Identificable {M O A : Type} (obs : M → O) (objetivo : M → A) : Prop :=
  ∀ u v, obs u = obs v → objetivo u = objetivo v

-- Procesar la misma evidencia no elimina una ambigüedad estructural.
theorem procesar {M O A B : Type} (obs : M → O) (f : O → B)
    (objetivo : M → A) (h : Identificable (fun m => f (obs m)) objetivo) :
    Identificable obs objetivo :=
  fun u v e => h u v (congrArg f e)

-- Incluso con la ley exacta, ningún decodificador acierta en ambos mundos.
theorem imposibleRecuperar {M O A : Type} (ley : M → O) (objetivo : M → A)
    (u v : M) (mismaLey : ley u = ley v) (difieren : objetivo u ≠ objetivo v) :
    ¬ ∃ decodificar : O → A, ∀ m, decodificar (ley m) = objetivo m := by
  rintro ⟨d, correcto⟩
  exact difieren ((correcto u).symm.trans ((congrArg d mismaLey).trans (correcto v)))

-- Dos mundos del relato. En ambos se compró un litro.
inductive Desayuno where
  | consumido | reservado

def boleta (_ : Desayuno) : Nat := 1

def queda : Desayuno → Bool
  | .consumido => false
  | .reservado => true

theorem boletaInsuficiente : ¬ Identificable boleta queda := by
  intro h
  have absurdo : false = true := h .consumido .reservado rfl
  cases absurdo

-- Se supone una inspección fiel y simultánea.
theorem abrir : Identificable (fun m => (boleta m, queda m)) queda :=
  fun _ _ e => congrArg Prod.snd e

end Tractatus.Dia05
