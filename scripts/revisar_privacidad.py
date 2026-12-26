#!/usr/bin/env python3
"""Revisa que el repositorio no tenga datos que identifiquen a un paciente.

Uso: revisar_privacidad.py [--preparados]
Sin opciones revisa los archivos versionados. Con --preparados revisa lo que
está por confirmarse. No detecta nombres sueltos ni iniciales.
"""
import re
import subprocess
import sys

PERMITIDOS = (".md", ".csv", ".py", ".gitignore", ".githooks/pre-commit")
RUT = re.compile(r"(?<![\w./-])(\d{1,2}\.\d{3}\.\d{3}|\d{7,8})\s?-\s?([\dkK])(?![\w-])")
RUT_PEGADO = re.compile(r"(?<![\w./-])(\d{7,8})([\dkK])(?![\w-])")
CAMPO = re.compile(
    r"^[\s>*|-]*(nombre del paciente|paciente|rut|run|n[°º.]*\s*(?:de )?ficha|"
    r"fecha de nacimiento|iniciales)\s*\**\s*:\s*\**[ \t]*([^\s*|_].*)$",
    re.IGNORECASE | re.MULTILINE,
)
FECHA = re.compile(r"\b(\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4}|\d{4}-\d{2}-\d{2})\b")


def digito(cuerpo):
    suma = sum(int(d) * (2 + i % 6) for i, d in enumerate(reversed(cuerpo)))
    return {10: "k", 11: "0"}.get(11 - suma % 11, str(11 - suma % 11))


def linea(texto, posicion):
    return texto.count("\n", 0, posicion) + 1


def revisar(ruta, texto):
    """Devuelve los hallazgos sin repetir el dato encontrado."""
    hallazgos = []
    if not ruta.endswith(PERMITIDOS):
        return ["tipo de archivo no permitido"]
    if RUT.search(ruta) or RUT_PEGADO.search(ruta):
        hallazgos.append("posible RUT en el nombre del archivo")
    if texto is None:
        return hallazgos + ["no es texto UTF-8"]
    for m in RUT.finditer(texto):
        hallazgos.append(f"línea {linea(texto, m.start())}: posible RUT")
    # El índice de literatura tiene PMID de 8 dígitos que parecen un RUT.
    for m in () if ruta == "literatura/indice.csv" else RUT_PEGADO.finditer(texto):
        if digito(m[1]) == m[2].lower():
            hallazgos.append(f"línea {linea(texto, m.start())}: posible RUT sin guion")
    if ruta.endswith(".md"):
        for m in CAMPO.finditer(texto):
            hallazgos.append(f"línea {linea(texto, m.start(1))}: campo de identificación lleno")
    if ruta.startswith("casos/") and ruta != "casos/README.md":
        for m in FECHA.finditer(texto):
            hallazgos.append(f"línea {linea(texto, m.start())}: fecha exacta")
    return hallazgos


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout


def main():
    preparados = "--preparados" in sys.argv[1:]
    orden = ["diff", "--cached", "--name-only", "--diff-filter=d", "-z"] if preparados else ["ls-files", "-z"]
    rutas = [r for r in git(*orden).decode().split("\0") if r]
    total = 0
    for ruta in rutas:
        try:
            texto = git("show", f":{ruta}").decode("utf-8")
        except UnicodeDecodeError:
            texto = None
        for h in revisar(ruta, texto):
            total += 1
            print(f"{ruta}: {h}")
    print(f"{len(rutas)} archivos revisados, {total} hallazgos.")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
