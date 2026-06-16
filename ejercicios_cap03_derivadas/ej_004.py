"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 4.
Hallar la derivada de:
    y = 1/sqrt(x)
Respuesta del libro: -1/(2 sqrt(x^3))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = 1/sp.sqrt(x)
respuesta_libro = -1/(2*sp.sqrt(x**3))
resolver(y, x, respuesta_libro)
