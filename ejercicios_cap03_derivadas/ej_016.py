"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 16.
Hallar la derivada de:  y = sqrt(3x) + raiz_cubica(x) + 1/x
Respuesta del libro: sqrt(3)/(2 sqrt(x)) + 1/(3 x^(2/3)) - 1/x^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.sqrt(3*x) + sp.cbrt(x) + 1/x
respuesta_libro = sp.sqrt(3)/(2*sp.sqrt(x)) + 1/(3*sp.cbrt(x**2)) - 1/x**2
resolver(y, x, respuesta_libro)
