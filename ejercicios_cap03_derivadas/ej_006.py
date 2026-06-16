"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 6.
Hallar la derivada de:
    y = 2x^2 - x
Respuesta del libro: 4x - 1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = 2*x**2 - x
respuesta_libro = 4*x - 1
resolver(y, x, respuesta_libro)
