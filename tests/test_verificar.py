import unittest

from scripts.verificar import RAIZ, comprobar, registro, revisar_auditoria


class Controles(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ficha = registro()[4]
        cls.md = (RAIZ / "entradas/05.md").read_text(encoding="utf-8")
        cls.lean = (RAIZ / "Tractatus/Dia05.lean").read_text(encoding="utf-8")

    def test_exportar(self):
        post, nombres = comprobar(self.ficha, self.md, self.lean)
        self.assertIn("Pregunté si podía declarar en el otro mundo.", post)
        self.assertIn("¿Qué diferencia existe entre dos mundos", post)
        self.assertIn("Tractatus.Dia05.boletaInsuficiente", nombres)
        self.assertNotIn("namespace", post)
        self.assertLessEqual(len(post), 3000)

    def test_rechazar_ediciones(self):
        for viejo, nuevo in [
            ("Die Tatsachen", "Tatsachen"),
            ("<!-- fin -->", "x" * 3001 + "\n<!-- fin -->"),
            (self.ficha["estudio"], "https://example.org"),
            ("theorem abrir", "theorem otroNombre"),
            ("**Alcance.**", ""),
        ]:
            with self.subTest(viejo=viejo), self.assertRaises(ValueError):
                comprobar(self.ficha, self.md.replace(viejo, nuevo), self.lean)

    def test_prohibir_admisiones(self):
        for palabra in ("sorry", "admit", "axiom"):
            with self.subTest(palabra=palabra), self.assertRaisesRegex(ValueError, "no admitida"):
                comprobar(self.ficha, self.md.replace("cases absurdo", palabra),
                          self.lean.replace("cases absurdo", palabra))

    def test_auditoria_incompleta_o_no_permitida(self):
        for salida in ("", "'p' depends on axioms: [sorryAx]", "'p' depends on axioms: [otra]"):
            with self.subTest(salida=salida), self.assertRaises(ValueError):
                revisar_auditoria(salida, ["p"])
        revisar_auditoria("'p' depends on axioms: [propext, Quot.sound]", ["p"])
