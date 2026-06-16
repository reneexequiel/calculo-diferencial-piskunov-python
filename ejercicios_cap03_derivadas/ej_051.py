"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 51.
Hallar la derivada de:  y = (1/2) tg^2(x)
Respuesta del libro: tg x sec^2 x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.tan(x)**2/2
respuesta_libro = sp.tan(x)/sp.cos(x)**2
resolver(y, x, respuesta_libro)
