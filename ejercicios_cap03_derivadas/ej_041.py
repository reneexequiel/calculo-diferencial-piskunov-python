"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 41.
Hallar la derivada de:  y = tg(ax + b)
Respuesta del libro: a/cos^2(ax + b)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a, b = sp.symbols('a b')
y = sp.tan(a*x + b)
respuesta_libro = a/sp.cos(a*x + b)**2
resolver(y, x, respuesta_libro)
