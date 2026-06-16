"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 38.
Hallar la derivada de:  y = sqrt(x + sqrt(x + sqrt(x)))
Respuesta del libro: (expresion larga; ver libro)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.sqrt(x + sp.sqrt(x + sp.sqrt(x)))
respuesta_libro = None
resolver(y, x, respuesta_libro)
