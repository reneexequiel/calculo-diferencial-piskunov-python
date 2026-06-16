# Cálculo Diferencial con Python (SymPy) — Piskunov

Ejercicios del libro *N. Piskunov, Cálculo Diferencial e Integral, Tomo I
(Editorial Mir, 1977)* resueltos en **Python con [SymPy](https://www.sympy.org/)**,
un archivo por ejercicio, con verificación automática contra la respuesta del libro.

> Los PDF de los libros **no** se incluyen en el repositorio (tienen copyright).

## Contenido

- [`ejercicios_cap03_derivadas/`](ejercicios_cap03_derivadas/) — **Capítulo III: Derivada y
  diferencial**. 191 ejercicios (todo el cálculo de derivadas del capítulo): derivadas
  explícitas, implícitas, paramétricas, diferenciales, derivadas de orden superior y de orden
  *n*. Ver el [README del capítulo](ejercicios_cap03_derivadas/README.md) para el detalle y la
  cobertura, y [`PENDIENTES.md`](ejercicios_cap03_derivadas/PENDIENTES.md) para lo que queda.

Estado de la verificación: **189/191 coinciden con el libro, 0 incorrectos, 2 por revisar**.

## Uso

```bash
python -m venv .venv
.venv/bin/pip install sympy

cd ejercicios_cap03_derivadas
../.venv/bin/python ej_001.py     # un ejercicio
../.venv/bin/python _runner.py    # todos, con resumen
```

Cada `ej_NNN.py` contiene el enunciado original como comentario, la solución con SymPy y una
comprobación de que el resultado coincide con la respuesta impresa en el libro.
