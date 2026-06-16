"""
Ejecuta todos los ejercicios ej_*.py de este capítulo y muestra un resumen.
Uso:
    python _runner.py            # resumen (una línea por ejercicio)
    python _runner.py -v         # además, la salida completa de cada uno
"""
import glob
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
VERBOSE = "-v" in sys.argv
archivos = sorted(glob.glob(os.path.join(AQUI, "ej_*.py")))

ok = rev = mal = err = 0
fallos = []
for f in archivos:
    nombre = os.path.basename(f)
    res = subprocess.run([sys.executable, f], capture_output=True, text=True)
    salida = res.stdout
    if res.returncode != 0:
        estado, err = "ERROR", err + 1
        fallos.append(nombre)
    elif re.search(r"REVISAR", salida):
        estado, rev = "REVISAR", rev + 1
    elif re.search(r"(?i)(coincide.*\?\s*False|¿Es 0\?\s*False)", salida):
        estado, mal = "NO COINCIDE", mal + 1
        fallos.append(nombre)
    else:
        estado, ok = "OK", ok + 1
    print(f"{nombre:14s} {estado}")
    if VERBOSE:
        print("-" * 50)
        sys.stdout.write(salida)
        print("-" * 50)

print("=" * 50)
print(f"Total: {len(archivos)}   OK: {ok}   REVISAR: {rev}   "
      f"NO COINCIDE: {mal}   ERROR: {err}")
if fallos:
    print("Revisar:", ", ".join(fallos))
