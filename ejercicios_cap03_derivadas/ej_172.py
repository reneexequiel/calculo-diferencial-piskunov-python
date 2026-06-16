"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 172.
Hallar y'' de:  y = 3x^3 - 2x^2 + 5x - 1
Respuesta del libro: y'' = 18x - 4
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = 3*x**3 - 2*x**2 + 5*x - 1
respuesta_libro = 18*x - 4
resolver_orden(y, x, 2, respuesta_libro)
