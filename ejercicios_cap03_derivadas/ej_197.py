"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 197.
Hallar d^2y/dx^2 de:  x^2 + y^2 = r^2
Respuesta del libro: d^2y/dx^2 = -r^2/y^3
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
r = sp.symbols('r')
F = x**2 + y**2 - r**2
respuesta_libro = -r**2/y**3
resolver_implicita2(F, x, y, respuesta_libro)
