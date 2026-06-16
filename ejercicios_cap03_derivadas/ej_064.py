"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 64.
Hallar la derivada de:  y = ln(ax + b)
Respuesta del libro: a/(ax + b)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a, b = sp.symbols('a b')
y = sp.ln(a*x + b)
respuesta_libro = a/(a*x + b)
resolver(y, x, respuesta_libro)
