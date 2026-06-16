"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 70.
Hallar la derivada de:  y = ln(x^3 - 2x + 5)
Respuesta del libro: (3x^2 - 2)/(x^3 - 2x + 5)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(x**3 - 2*x + 5)
respuesta_libro = (3*x**2 - 2)/(x**3 - 2*x + 5)
resolver(y, x, respuesta_libro)
