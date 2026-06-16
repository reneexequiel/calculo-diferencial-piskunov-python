"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 196.
Hallar d^2y/dx^2 de:  b^2 x^2 + a^2 y^2 = a^2 b^2
Respuesta del libro: d^2y/dx^2 = -b^4/(a^2 y^3)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
a, b = sp.symbols('a b')
F = b**2*x**2 + a**2*y**2 - a**2*b**2
respuesta_libro = -b**4/(a**2*y**3)
resolver_implicita2(F, x, y, respuesta_libro)
