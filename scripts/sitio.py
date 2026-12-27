"""Publica el catálogo de la serie como HTML estático. Ejecutar con python3 -m scripts.sitio."""
from html import escape as esc
from pathlib import Path
import re
import shutil
from textwrap import shorten

from scripts.verificar import RAIZ, comprobar, exigir, registro

REPO = "https://github.com/ljofreflor/wittgenstein-despues-de-chatgpt"
BASE = "https://ljofreflor.github.io/wittgenstein-despues-de-chatgpt/"
SERIE = "Wittgenstein después de LLM"
DESCRIPCION = "Una lectura del Tractatus, proposición por proposición, a la luz de los modelos de lenguaje."
MARCA = re.compile(r"\[([^\]]+)\]\(([^)]+)\)|\*\*([^*]+)\*\*|\*([^*]+)\*|`([^`]+)`")


def linea(texto):
    """Solo la sintaxis en línea de los anexos. Escapa el HTML y limita los destinos."""
    partes = []
    i = 0
    for m in MARCA.finditer(texto):
        partes.append(esc(texto[i:m.start()]))
        etiqueta, url, negrita, cursiva, codigo = m.groups()
        if url:
            if re.fullmatch(r"\d+\.md", url):
                url = "../dia-" + url[:-3] + "/"
            elif re.fullmatch(r"\.\./Tractatus/Dia\d+\.lean", url):
                url = REPO + "/blob/main/" + url[3:]
            else:
                exigir(re.fullmatch(r"https://[^\s]+", url), f"Enlace no reconocido {url}")
            partes.append(f'<a href="{esc(url)}">{linea(etiqueta)}</a>')
        elif negrita:
            partes.append(f"<strong>{esc(negrita)}</strong>")
        elif cursiva:
            partes.append(f"<em>{esc(cursiva)}</em>")
        else:
            partes.append(f"<code>{esc(codigo)}</code>")
        i = m.end()
    return "".join(partes) + esc(texto[i:])


def leer(d):
    n = f"{d['dia']:02}"
    md = (RAIZ / f"entradas/{n}.md").read_text(encoding="utf-8")
    codigo = (RAIZ / f"Tractatus/Dia{n}.lean").read_text(encoding="utf-8")
    post, nombres = comprobar(d, md, codigo)
    titulo, cuerpo = post.split("\n\n", 1)
    titulo = titulo.split(": ", 1)[1]
    relato, refs = cuerpo.split("\nReferencias\n")
    fuentes, taller = md.split("## Fuentes y lectura")[1].split("## Taller de Lean 4")
    lista = fuentes.strip().splitlines()
    exigir(all(s.startswith("- ") for s in lista), f"Revisa la lista de fuentes del día {n}")
    return dict(**d, n=n, titulo=titulo, relato=relato.strip(), refs=refs,
                fuentes=lista, taller=taller.split("```lean")[0].strip(),
                codigo=codigo, pruebas=len(nombres))


def pagina(contenido, titulo=SERIE, descripcion=DESCRIPCION, ruta=""):
    raiz = "../" if ruta else "./"
    tipo = "article" if ruta else "website"
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titulo)}</title>
<meta name="description" content="{esc(descripcion)}">
<meta name="author" content="Leonardo Jofré">
<link rel="canonical" href="{BASE}{ruta}">
<meta property="og:url" content="{BASE}{ruta}">
<meta property="og:title" content="{esc(titulo)}">
<meta property="og:description" content="{esc(descripcion)}">
<meta property="og:type" content="{tipo}">
<meta property="og:site_name" content="{SERIE}">
<link rel="icon" href="{raiz}marca.svg">
<link rel="stylesheet" href="{raiz}estilo.css">
<script defer src="{raiz}lectura.js"></script>
</head>
<body id="inicio">
<a class="salto" href="#lectura">Ir al contenido</a>
<header class="barra">
  <a class="autor" href="{raiz}"><img width="34" height="34" src="{raiz}marca.svg" alt="">Leonardo Jofré</a>
  <nav aria-label="Principal"><a href="{raiz}#indice">Índice</a>
    <a class="acerca" href="{raiz}#serie">Sobre la serie</a><a href="{REPO}">GitHub <svg aria-hidden="true" viewBox="0 0 12 12" width="10" height="10">
      <path d="M1 11 11 1M2 1H11V10" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></a></nav>
</header>
<main id="lectura">{contenido}</main>
<footer><a href="{raiz}">{SERIE}</a><a href="#inicio">Volver arriba ↑</a></footer>
</body>
</html>
"""


def portada(datos):
    filas = []
    for d in datos:
        n = d['n']
        filas.append(f"""<li><a href="dia-{n}/">
          <span class="dia">Día {n}</span><span class="nombre">{esc(d['titulo'])}</span>
          <span class="ref">§ {esc(d['proposicion'])}</span><span class="ir" aria-hidden="true">→</span>
          </a></li>""")
    return pagina(f"""
<section class="portada">
 <div>
  <p class="rotulo">Ensayos sobre el Tractatus</p>
  <h1>Wittgenstein<br><em>después de</em> LLM<span>.</span></h1>
  <p class="bajada">{DESCRIPCION}</p>
  <a class="boton" href="dia-01/">Empezar a leer <span>→</span></a>
 </div>
 <img class="figura" width="480" height="365" src="espacio.svg" alt="">
</section>
<section id="indice">
 <div class="cabecera">
  <h2>Índice <sup>({len(datos)})</sup></h2>
  <label id="buscador" hidden><svg aria-hidden="true" viewBox="0 0 24 24" width="19" height="19"
    fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="10" cy="10" r="7"/>
    <path d="m15 15 6 6"/></svg>
    <input type="search" aria-label="Buscar por día, título o proposición" placeholder="Buscar título, día o §">
  </label>
 </div>
 <ol>{"".join(filas)}</ol>
 <p id="estado" role="status"></p>
</section>
<section id="serie">
 <h2>Sobre la serie</h2>
 <div><p>¿Qué se puede saber del contenido de un refrigerador leyendo la boleta del supermercado?
 En <a href="dia-05/">La geometría de la verdad</a> esa pregunta se convierte en un problema de identificabilidad.</p>
 <p>Cada ensayo parte de una proposición del <em>Tractatus logico-philosophicus</em> de Ludwig Wittgenstein.
 La acompaño con una traducción de trabajo, una lectura de Russell y un estudio sobre modelos de lenguaje.</p>
 <p>Al final de cada entrada hay un taller de Lean 4. Las pruebas comprueban las consecuencias de los supuestos que elegimos.
 La interpretación filosófica queda abierta a discusión.</p>
 <p>El día 5 conserva el borrador original de la conversación. La etiqueta «Borrador reconstruido»
 distingue las versiones que todavía falta cotejar con sus originales.</p></div>
</section>""")


def enlace(d, anterior):
    texto = "← Anterior" if anterior else "Siguiente →"
    return f"""<a href="../dia-{d['n']}/"><small>{texto} · Día {d['n']}</small>
               <span>{esc(d['titulo'])}</span></a>"""


def entrada(datos, i):
    d = datos[i]
    n, titulo, ref = d["n"], esc(d["titulo"]), esc(d["proposicion"])
    inicio, resto = d["relato"].split(f"\n\n{ref}\n\n", 1)
    aleman, espanol, resto = resto.split("\n\n", 2)

    def parrafos(texto):
        return "\n".join(f"<p>{esc(p)}</p>" for p in texto.split("\n\n"))

    fuentes = "".join(f"<li>{linea(s[2:])}</li>" for s in d["fuentes"])
    taller = "".join(f"<p>{linea(p)}</p>" for p in d["taller"].split("\n\n"))
    indice = '<a href="../#indice"><small>Índice</small><span>Todas las entradas</span></a>'
    antes = enlace(datos[i-1], True) if i else indice
    despues = enlace(datos[i+1], False) if i+1 < len(datos) else indice
    cantidad = "1 teorema" if d["pruebas"] == 1 else f"{d['pruebas']} teoremas"
    return pagina(f"""
<article>
 <header>
  <a class="volver" href="../#indice">← {SERIE}</a>
  <p class="rotulo">Día {n} &nbsp; / &nbsp; § {ref}</p>
  <h1>{titulo}</h1>
  <div class="datos"><span>{esc(d['origen'])}</span>
    <button id="copiar" aria-live="polite" hidden>Copiar enlace</button></div>
 </header>
 <div class="ensayo">
  {parrafos(inicio)}
  <blockquote>
    <small>Tractatus · § {ref}</small>
    <p lang="de">{esc(aleman)}</p>
    <p>{esc(espanol)}</p>
    <small>Traducción de trabajo</small>
  </blockquote>
  {parrafos(resto)}
 </div>
 <section class="anexo" id="fuentes">
   <h2>Fuentes y lectura</h2><ul>{fuentes}</ul>
   <details><summary>Referencias de la entrada</summary>{parrafos(d['refs'])}</details>
 </section>
 <section class="anexo" id="lean">
   <h2>Taller de Lean 4</h2>{taller}
   <details><summary>Ver código · {cantidad}</summary>
     <pre tabindex="0" aria-label="Código Lean del día {n}"><code>{esc(d['codigo'])}</code></pre>
   </details>
 </section>
 <nav class="pasar" aria-label="Más entradas">{antes}{despues}</nav>
</article>""", f"{d['titulo']} · Día {d['dia']} | {SERIE}",
                  shorten(inicio, width=170, placeholder="…"), f"dia-{n}/")


def construir(destino: Path):
    datos = [leer(d) for d in registro()]
    if destino.exists():
        shutil.rmtree(destino)
    destino.mkdir()
    for archivo in ("estilo.css", "lectura.js", "marca.svg", "espacio.svg"):
        shutil.copyfile(RAIZ / "web" / archivo, destino / archivo)
    (destino / "index.html").write_text(portada(datos), encoding="utf-8")
    for i, d in enumerate(datos):
        carpeta = destino / f"dia-{d['n']}"
        carpeta.mkdir()
        (carpeta / "index.html").write_text(entrada(datos, i), encoding="utf-8")


if __name__ == "__main__":
    construir(RAIZ / "_site")
    print("Sitio generado en _site/")
