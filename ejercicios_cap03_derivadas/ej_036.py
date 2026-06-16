"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 36.
Hallar la derivada de:  y = raiz_cubica(x^2 + x + 1)
Respuesta del libro: (2x + 1)/(3 (x^2 + x + 1)^(2/3))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.cbrt(x**2 + x + 1)
respuesta_libro = (2*x + 1)/(3*sp.cbrt((x**2 + x + 1)**2))
resolver(y, x, respuesta_libro)
