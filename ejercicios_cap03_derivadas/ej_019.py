"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 19.
Hallar la derivada de:  y = raiz_cubica(x^2) - 2 sqrt(x) + 5
Respuesta del libro: 2/(3 x^(1/3)) - 1/sqrt(x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.cbrt(x**2) - 2*sp.sqrt(x) + 5
respuesta_libro = 2/(3*sp.cbrt(x)) - 1/sp.sqrt(x)
resolver(y, x, respuesta_libro)
