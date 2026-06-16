"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 24.
Hallar la derivada de:  y = 2x^4 / (b^3 - x^3)
Respuesta del libro: 2x^3(4b^3 - x^3)/(b^3 - x^3)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
b = sp.symbols('b')
y = 2*x**4/(b**3 - x**3)
respuesta_libro = 2*x**3*(4*b**3 - x**3)/(b**3 - x**3)**2
resolver(y, x, respuesta_libro)
