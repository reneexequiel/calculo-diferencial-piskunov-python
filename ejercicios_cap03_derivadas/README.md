# Ejercicios — Capítulo III: Derivada y diferencial

Ejercicios resueltos con **SymPy** del libro:
*N. Piskunov — Cálculo Diferencial e Integral, Tomo I (Editorial Mir, 1977)*,
sección **"Ejercicios para el capítulo III"** (págs. 132–149).

Los PDF son un **escaneo de imágenes** (sin texto). Cada ejercicio se transcribió
leyendo las páginas como imágenes; la comprobación automática contra la respuesta
del libro sirve de red de seguridad frente a erratas de transcripción.

## Estructura

- `ej_NNN.py` — un archivo por ejercicio. Cada uno contiene:
  - El enunciado original como comentario (docstring) y la respuesta del libro.
  - La función definida con SymPy.
  - El cálculo (derivada / diferencial / etc.) y una **comprobación** contra el libro.
- `_util.py` — funciones de apoyo y la comprobación `iguales` (simbólica + numérica).
- `_generar.py` — generador: contiene los datos de todos los ejercicios y produce los `ej_NNN.py`.
- `_runner.py` — ejecuta todos los `ej_*.py` y muestra un resumen.
- `PENDIENTES.md` — ejercicios del capítulo aún no incluidos (problemas geométricos / aplicados).

## Cómo ejecutar

Requiere SymPy (instalado en el entorno virtual `.venv` de la carpeta del proyecto):

```bash
# un ejercicio
../.venv/bin/python ej_001.py

# todos, con resumen
../.venv/bin/python _runner.py

# regenerar todos los archivos desde _generar.py
../.venv/bin/python _generar.py
```

## Cobertura

Incluye **todos los ejercicios de cálculo de derivadas** del capítulo:

| Ejercicios | Tema | Técnica SymPy |
|---|---|---|
| 1–9     | Derivada por definición y pendiente en un punto | `diff`, `subs` |
| 10–109  | Derivadas (polinómicas, racionales, radicales, trig, exp, log, x^x) | `diff` |
| 110–141 | Diferenciación logarítmica e inversas trigonométricas | `diff` |
| 142–151 | Funciones implícitas (dy/dx) | `idiff` |
| 152–160 | Funciones paramétricas (dy/dx) | `(dy/dt)/(dx/dt)` |
| 162–165 | Diferenciales (dy = y' dx) | `diff` |
| 166–168 | Incrementos y diferenciales (numérico) | `subs`, `float` |
| 172–185 | Derivadas de orden superior (orden concreto) | `diff(y,x,k)` |
| 186–193 | Derivadas de orden n (n simbólico) | verificación para n=1..4 |
| 194     | Demostración (y'' - 2y' + 2y = 0) | `diff` |
| 195–197 | Segunda derivada de funciones implícitas | `idiff(F,y,x,2)`, verificación sobre la curva |

Los ejercicios marcados `REVISAR` (38, 49) calculan la derivada correctamente, pero
su respuesta impresa es una expresión larga que no se transcribió para comparar.

Lo que falta (problemas de otra naturaleza) está listado en `PENDIENTES.md`.
