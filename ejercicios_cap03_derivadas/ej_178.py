"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 178.
Hallar y''' de:  y = a x^2 + b x + c
Respuesta del libro: y''' = 0
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a, b, c = sp.symbols('a b c')
y = a*x**2 + b*x + c
respuesta_libro = 0
resolver_orden(y, x, 3, respuesta_libro)
