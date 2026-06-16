"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 32.
Hallar la derivada de:  y = sqrt(x^2 + a^2)
Respuesta del libro: x/sqrt(x^2 + a^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a = sp.symbols('a')
y = sp.sqrt(x**2 + a**2)
respuesta_libro = x/sp.sqrt(x**2 + a**2)
resolver(y, x, respuesta_libro)
