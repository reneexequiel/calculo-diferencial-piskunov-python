"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 193.
Hallar la derivada de orden n de:  y = x sen x
Respuesta del libro: y^(n) = x sen(x + n pi/2) - n cos(x + n pi/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
n = sp.symbols('n', positive=True, integer=True)
y = x*sp.sin(x)
formula_libro = x*sp.sin(x + n*sp.pi/2) - n*sp.cos(x + n*sp.pi/2)
resolver_orden_n(y, x, n, formula_libro)
