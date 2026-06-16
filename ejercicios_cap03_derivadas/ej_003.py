"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 3.
Hallar la derivada de:
    y = sqrt(x)
Respuesta del libro: 1/(2 sqrt(x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.sqrt(x)
respuesta_libro = 1/(2*sp.sqrt(x))
resolver(y, x, respuesta_libro)
