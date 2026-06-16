"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 14.
Hallar la derivada de:  y = 2a·x^3 - x^2/b + c
Respuesta del libro: 6a x^2 - 2x/b
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a, b, c = sp.symbols('a b c')
y = 2*a*x**3 - x**2/b + c
respuesta_libro = 6*a*x**2 - 2*x/b
resolver(y, x, respuesta_libro)
