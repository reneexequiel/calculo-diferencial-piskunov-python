"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 37.
Hallar la derivada de:  y = (1 + raiz_cubica(x))^3
Respuesta del libro: (1 + 1/x^(1/3))^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (1 + sp.cbrt(x))**3
respuesta_libro = (1 + 1/sp.cbrt(x))**2
resolver(y, x, respuesta_libro)
