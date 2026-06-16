"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 10.
Hallar la derivada de:  y = x^4 + 3x^2 - 6
Respuesta del libro: 4x^3 + 6x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x**4 + 3*x**2 - 6
respuesta_libro = 4*x**3 + 6*x
resolver(y, x, respuesta_libro)
