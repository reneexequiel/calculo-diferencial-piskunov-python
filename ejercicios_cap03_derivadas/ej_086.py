"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 86.
Hallar la derivada de:  y = c^(a^2 - x^2)
Respuesta del libro: -2x c^(a^2-x^2) ln c
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, a = sp.symbols('x a')
c = sp.symbols('c', positive=True)
y = c**(a**2 - x**2)
respuesta_libro = -2*x*c**(a**2 - x**2)*sp.ln(c)
resolver(y, x, respuesta_libro)
