"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 128.
Hallar la derivada de:  f(x) = arccos(ln x)
Respuesta del libro: -1/(x sqrt(1-ln^2 x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.acos(sp.ln(x))
respuesta_libro = -1/(x*sp.sqrt(1-sp.ln(x)**2))
resolver(y, x, respuesta_libro)
