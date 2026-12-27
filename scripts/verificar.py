"""Revisión reproducible del manuscrito y de las pruebas. Python 3.10+, sin paquetes."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

RAIZ = Path(__file__).resolve().parents[1]
CODIGO = re.compile(r"^```lean\n(.*?)\n```$", re.M | re.S)
PERMITIDOS = {"propext", "Quot.sound"}
ORDEN = ["1", "1.1", "1.11", "1.12", "1.13", "1.2", "1.21", "2", "2.01", "2.011", "2.012"]


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def registro():
    datos = json.loads((RAIZ / "serie.json").read_text(encoding="utf-8"))
    exigir(len(datos) >= 10, "Faltan entradas de la primera serie")
    refs = [d["proposicion"] for d in datos]
    exigir(len(refs) == len(set(refs)), "Proposición repetida")
    exigir(refs == ORDEN[:len(refs)], "Revisa el orden del Tractatus y el registro de proposiciones")
    exigir([d["dia"] for d in datos] == list(range(1, len(datos)+1)), "Días discontinuos")
    return datos


def comprobar(d, md, codigo):
    dia, ref = d["dia"], d["proposicion"]
    n = f"{dia:02}"
    titulo = md.splitlines()[0]
    exigir(titulo.startswith(f"# Wittgenstein después de LLM | Día {dia}: "), "Encabezado incorrecto")
    exigir(f"§{ref} · {d['origen']} ·" in md, "Procedencia o número de proposición incorrectos")
    exigir(md.count("<!-- texto -->") == md.count("<!-- fin -->") == 1, "Delimitadores del post")
    seccion = md.split("<!-- texto -->")[1]
    exigir("<!-- fin -->" in seccion, "Fin fuera de orden")
    cuerpo, anexo = seccion.split("<!-- fin -->")
    cita = f"""{ref}

"{d['aleman']}"

"{d['traduccion']}"."""
    exigir("\n" + cita + "\n" in cuerpo, "Aforismo o traducción distintos del catálogo")
    exigir("Russell" in cuerpo and "\nReferencias\n" in cuerpo, "Faltan Russell o referencias")
    exigir(d["estudio"].startswith("https://") and f"({d['estudio']})" in anexo,
           "Falta el estudio vinculado")
    exigir("## Fuentes y lectura" in anexo and "## Taller de Lean 4" in anexo
           and "**Alcance.**" in anexo, "Faltan fuentes, taller o alcance")
    exigir(f"(../Tractatus/Dia{n}.lean)" in anexo, "Enlace a otro módulo")
    exigir(CODIGO.findall(anexo) == [codigo.rstrip()] and md.count("```") == 2,
           "El bloque Lean no coincide con el módulo. Ejecuta --sincronizar")
    exigir(f"namespace Tractatus.Dia{n}\n" in codigo, "Espacio de nombres incorrecto")
    exigir(not re.search(r"\b(sorry|admit|axiom|opaque|unsafe|native_decide)\b", codigo),
           "Construcción no admitida en el taller")
    nombres = re.findall(r"^theorem ([A-Za-z][A-Za-z0-9_]*)\b", codigo, re.M)
    exigir(nombres and len(nombres) == len(re.findall(r"\b(?:theorem|lemma)\b", codigo)),
           "Declara los teoremas como 'theorem nombre' al inicio de la línea")
    post = titulo[2:] + "\n\n" + cuerpo.strip()
    exigir(len(post) <= 3000, f"{len(post)} caracteres, máximo 3000")
    return post, [f"Tractatus.Dia{n}.{x}" for x in nombres]


def revisar_auditoria(salida, nombres):
    for nombre in nombres:
        patron = rf"^'{re.escape(nombre)}' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])$"
        hallado = re.search(patron, salida, re.M)
        exigir(hallado, f"Sin auditoría para {nombre}")
        usados = set((hallado.group(1) or "").split(", ")) - {""}
        exigir(usados <= PERMITIDOS, f"{nombre} usa {usados - PERMITIDOS}")


def auditar(nombres):
    subprocess.run(["lake", "build"], cwd=RAIZ, check=True)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Auditoria.lean"
        path.write_text("import Tractatus\n" + "".join(f"#print axioms {n}\n" for n in nombres),
                        encoding="utf-8")
        run = subprocess.run(["lake", "env", "lean", str(path)], cwd=RAIZ, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(run.stdout, end="")
        run.check_returncode()
        revisar_auditoria(run.stdout, nombres)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--texto", type=int, help="Copia para LinkedIn, sin anexo, por día")
    grupo.add_argument("--editorial", action="store_true", help="Solo revisión editorial")
    grupo.add_argument("--sincronizar", action="store_true", help="Actualiza los bloques desde .lean")
    args = parser.parse_args()
    filas = registro()
    dias = [f"{d['dia']:02}" for d in filas]
    exigir({p.name for p in (RAIZ / "entradas").glob("*.md")} ==
           {f"{n}.md" for n in dias}, "Entradas ausentes o fuera del catálogo")
    exigir({str(p.relative_to(RAIZ)) for p in (RAIZ/"Tractatus").rglob("*.lean")} ==
           {f"Tractatus/Dia{n}.lean" for n in dias}, "Módulos ausentes o fuera del catálogo")
    raiz = (RAIZ / "Tractatus.lean").read_text(encoding="utf-8")
    exigir(raiz.splitlines() == [f"import Tractatus.Dia{n}" for n in dias], "Revisa Tractatus.lean")
    posts, nombres = {}, []
    indice = (RAIZ / "README.md").read_text(encoding="utf-8")
    for d, n in zip(filas, dias):
        path = RAIZ / f"entradas/{n}.md"
        exigir(f"(entradas/{n}.md)" in indice, f"Falta día {n} en el índice")
        md = path.read_text(encoding="utf-8")
        codigo = (RAIZ / f"Tractatus/Dia{n}.lean").read_text(encoding="utf-8")
        if args.sincronizar:
            md = CODIGO.sub(lambda _: "```lean\n" + codigo.rstrip() + "\n```", md)
        try:
            post, lista = comprobar(d, md, codigo)
        except ValueError as e:
            raise ValueError(f"Día {n} · {e}") from e
        if args.sincronizar:
            path.write_text(md, encoding="utf-8")
        posts[d["dia"]] = post
        nombres.extend(lista)
        if args.texto is None:
            print(f"Día {n} · §{d['proposicion']} · {len(post)} caracteres · {len(lista)} teorema(s)")
    if args.texto is not None:
        exigir(args.texto in posts, "Día fuera del catálogo")
        print(posts[args.texto])
    elif not args.editorial:
        auditar(nombres)
        print(f"OK · {len(filas)} entradas y {len(nombres)} teoremas auditados")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"Error: {error}")
