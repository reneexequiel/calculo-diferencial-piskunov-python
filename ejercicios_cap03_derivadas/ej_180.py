"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 180.
Hallar y''' de:  y = tg x
Respuesta del libro: y''' = 6 sec^4 x - 4 sec^2 x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.tan(x)
respuesta_libro = 6/sp.cos(x)**4 - 4/sp.cos(x)**2
resolver_orden(y, x, 3, respuesta_libro)
