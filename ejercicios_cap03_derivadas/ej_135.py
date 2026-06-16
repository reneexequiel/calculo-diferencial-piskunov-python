"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 135.
Hallar la derivada de:  y = arctg(4 sen x/(3 + 5 cos x))
Respuesta del libro: 4/(5+3 cos x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.atan(4*sp.sin(x)/(3+5*sp.cos(x)))
respuesta_libro = 4/(5+3*sp.cos(x))
resolver(y, x, respuesta_libro)
