"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 44.
Hallar la derivada de:  y = cotg^2(5x)
Respuesta del libro: -10 cotg 5x cosec^2 5x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.cot(5*x)**2
respuesta_libro = -10*sp.cot(5*x)/sp.sin(5*x)**2
resolver(y, x, respuesta_libro)
