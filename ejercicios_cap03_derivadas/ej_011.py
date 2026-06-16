"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 11.
Hallar la derivada de:  y = 6x^3 - x^2
Respuesta del libro: 18x^2 - 2x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = 6*x**3 - x**2
respuesta_libro = 18*x**2 - 2*x
resolver(y, x, respuesta_libro)
