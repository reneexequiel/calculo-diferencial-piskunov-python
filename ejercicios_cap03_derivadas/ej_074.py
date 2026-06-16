"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 74.
Hallar la derivada de:  y = ln(ln x)
Respuesta del libro: 1/(x ln x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.ln(sp.ln(x))
respuesta_libro = 1/(x*sp.ln(x))
resolver(y, x, respuesta_libro)
