"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 12.
Hallar la derivada de:  y = x^5/(a+b) - x^2/(a-b) - x
Respuesta del libro: 5x^4/(a+b) - 2x/(a-b) - 1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a, b = sp.symbols('a b')
y = x**5/(a+b) - x**2/(a-b) - x
respuesta_libro = 5*x**4/(a+b) - 2*x/(a-b) - 1
resolver(y, x, respuesta_libro)
