"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 174.
Hallar y^(6) de:  y = x^6
Respuesta del libro: y^(6) = 6! = 720
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = x**6
respuesta_libro = sp.factorial(6)
resolver_orden(y, x, 6, respuesta_libro)
