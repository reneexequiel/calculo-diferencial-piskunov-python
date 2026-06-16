"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 31.
Hallar la derivada de:  y = (x^2 + a^2)^3
Respuesta del libro: 6x(x^2 + a^2)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a = sp.symbols('a')
y = (x**2 + a**2)**3
respuesta_libro = 6*x*(x**2 + a**2)**2
resolver(y, x, respuesta_libro)
