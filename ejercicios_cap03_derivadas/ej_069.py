"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 69.
Hallar la derivada de:  y = ln(x^2 + x)
Respuesta del libro: (2x + 1)/(x^2 + x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.ln(x**2 + x)
respuesta_libro = (2*x + 1)/(x**2 + x)
resolver(y, x, respuesta_libro)
