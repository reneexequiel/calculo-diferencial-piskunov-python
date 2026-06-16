"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 82.
Hallar la derivada de:  y = e^(ax)
Respuesta del libro: a e^(ax)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a')
y = sp.exp(a*x)
respuesta_libro = a*sp.exp(a*x)
resolver(y, x, respuesta_libro)
