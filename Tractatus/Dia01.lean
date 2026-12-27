namespace Tractatus.Dia01

-- Un mundo asigna a cada pregunta elemental si se da o no lo que describe.
abbrev Mundo (Hecho : Type) := Hecho → Bool

-- La igualdad aquí es extensional. No guardamos atributos ocultos del mundo.
theorem mismosHechos {H : Type} (u v : Mundo H)
    (coinciden : ∀ h, u h = v h) : u = v :=
  funext coinciden

end Tractatus.Dia01
