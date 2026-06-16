"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 195.
Hallar d^2y/dx^2 de:  y^2 = 4ax
Respuesta del libro: d^2y/dx^2 = -4a^2/y^3
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
a = sp.symbols('a')
F = y**2 - 4*a*x
respuesta_libro = -4*a**2/y**3
resolver_implicita2(F, x, y, respuesta_libro)
