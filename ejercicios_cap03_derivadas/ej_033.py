"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 33.
Hallar la derivada de:  y = (a + x) sqrt(a - x)
Respuesta del libro: (a - 3x)/(2 sqrt(a - x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, a = sp.symbols('x a', positive=True)
y = (a + x)*sp.sqrt(a - x)
respuesta_libro = (a - 3*x)/(2*sp.sqrt(a - x))
resolver(y, x, respuesta_libro)
