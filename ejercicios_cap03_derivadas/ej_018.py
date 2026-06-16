"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 18.
Hallar la derivada de:  y = x/m + m/x + x^2/n^2 + n^2/x^2
Respuesta del libro: 1/m - m/x^2 + 2x/n^2 - 2 n^2/x^3
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
m, n = sp.symbols('m n')
y = x/m + m/x + x**2/n**2 + n**2/x**2
respuesta_libro = 1/m - m/x**2 + 2*x/n**2 - 2*n**2/x**3
resolver(y, x, respuesta_libro)
