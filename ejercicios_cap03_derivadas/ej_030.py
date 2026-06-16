"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 30.
Hallar la derivada de:  y = (2x^2 - 3)^2
Respuesta del libro: 8x(2x^2 - 3)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (2*x**2 - 3)**2
respuesta_libro = 8*x*(2*x**2 - 3)
resolver(y, x, respuesta_libro)
