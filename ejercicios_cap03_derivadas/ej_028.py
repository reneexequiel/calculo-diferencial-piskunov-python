"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 28.
Hallar la derivada de:  y = (x^3 + 1)/(x^2 - x - 2)
Respuesta del libro: (x^4 - 2x^3 - 6x^2 - 2x + 1)/(x^2 - x - 2)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (x**3 + 1)/(x**2 - x - 2)
respuesta_libro = (x**4 - 2*x**3 - 6*x**2 - 2*x + 1)/(x**2 - x - 2)**2
resolver(y, x, respuesta_libro)
