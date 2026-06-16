"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 164.
Hallar la diferencial de:  y = (1/3) tg^3 x + tg x
Respuesta del libro: dy = sec^4 x dx
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.tan(x)**3/3 + sp.tan(x)
coef_libro = 1/sp.cos(x)**4
resolver_diferencial(y, x, coef_libro)
