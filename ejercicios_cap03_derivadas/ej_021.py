"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 21.
Hallar la derivada de:  y = (1 + 4x^3)(1 + 2x^2)
Respuesta del libro: 4x(1 + 3x + 10x^3)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (1 + 4*x**3)*(1 + 2*x**2)
respuesta_libro = 4*x*(1 + 3*x + 10*x**3)
resolver(y, x, respuesta_libro)
