"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 22.
Hallar la derivada de:  y = x(2x - 1)(3x + 2)
Respuesta del libro: 2(9x^2 + x - 1)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x*(2*x - 1)*(3*x + 2)
respuesta_libro = 2*(9*x**2 + x - 1)
resolver(y, x, respuesta_libro)
