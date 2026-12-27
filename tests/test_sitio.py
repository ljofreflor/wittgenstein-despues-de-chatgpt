from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import urljoin, urlsplit

from scripts.sitio import BASE, REPO, construir, linea
from scripts.verificar import RAIZ, registro


class Pagina(HTMLParser):
    def __init__(self, archivo):
        super().__init__()
        self.ids, self.enlaces, self.texto = set(), [], []
        self.feed(archivo.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        for nombre, valor in attrs:
            if nombre == "id":
                self.ids.add(valor)
            elif nombre in {"href", "src"}:
                self.enlaces.append(valor)

    def handle_data(self, dato):
        self.texto.append(dato)


class Sitio(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        carpeta = TemporaryDirectory()
        cls.addClassCleanup(carpeta.cleanup)
        cls.destino = Path(carpeta.name) / "web"
        construir(cls.destino)
        cls.paginas = {BASE + p.relative_to(cls.destino).as_posix().removesuffix("index.html"): Pagina(p)
                       for p in cls.destino.rglob("index.html")}

    def test_catalogo_y_contenido(self):
        self.assertEqual(len(self.paginas), 1 + len(registro()))
        for d in registro():
            n = f"{d['dia']:02}"
            ruta = f"dia-{n}/"
            with self.subTest(dia=n):
                self.assertIn(ruta, self.paginas[BASE].enlaces)
                pagina = self.paginas[BASE + ruta]
                self.assertIn(BASE + ruta, pagina.enlaces)
                self.assertIn(d["estudio"], pagina.enlaces)
                self.assertIn(REPO + f"/blob/main/Tractatus/Dia{n}.lean", pagina.enlaces)
                self.assertIn(d["origen"], pagina.texto)
                self.assertIn((RAIZ / f"Tractatus/Dia{n}.lean").read_text(encoding="utf-8"), pagina.texto)
                md = (RAIZ / f"entradas/{n}.md").read_text(encoding="utf-8")
                texto = md.split("<!-- texto -->")[1].split("<!-- fin -->")[0]
                for linea_md in texto.strip().splitlines():
                    if linea_md not in ("", "Referencias", d["proposicion"]):
                        self.assertIn(linea_md, "".join(pagina.texto))

    def test_enlaces_y_anclas_en_subdirectorio(self):
        for origen, pagina in self.paginas.items():
            for href in pagina.enlaces:
                destino = urlsplit(urljoin(origen, href))
                self.assertEqual(destino.scheme, "https")
                if destino.netloc == urlsplit(BASE).netloc:
                    url = destino._replace(fragment="").geturl()
                    self.assertTrue(url.startswith(BASE), url)
                    if url in self.paginas:
                        if destino.fragment:
                            self.assertIn(destino.fragment, self.paginas[url].ids)
                    else:
                        self.assertTrue((self.destino / url.removeprefix(BASE)).is_file(), url)

    def test_escapar_html(self):
        self.assertEqual(linea("<em>"), "&lt;em&gt;")
        with self.assertRaises(ValueError):
            linea("[leer](javascript:algo)")
