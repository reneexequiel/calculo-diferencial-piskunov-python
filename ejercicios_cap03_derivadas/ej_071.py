"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 71.
Hallar la derivada de:  y = x ln x
Respuesta del libro: ln x + 1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x*sp.ln(x)
respuesta_libro = sp.ln(x) + 1
resolver(y, x, respuesta_libro)
