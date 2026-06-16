"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 23.
Hallar la derivada de:  y = (2x - 1)(x^2 - 6x + 3)
Respuesta del libro: 6x^2 - 26x + 12
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (2*x - 1)*(x**2 - 6*x + 3)
respuesta_libro = 6*x**2 - 26*x + 12
resolver(y, x, respuesta_libro)
