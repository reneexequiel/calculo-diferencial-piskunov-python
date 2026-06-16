"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 186.
Hallar la derivada de orden n de:  y = cos(ax)
Respuesta del libro: y^(n) = a^n cos(ax + n pi/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
n = sp.symbols('n', positive=True, integer=True)
y = sp.cos(a*x)
formula_libro = a**n*sp.cos(a*x + n*sp.pi/2)
resolver_orden_n(y, x, n, formula_libro)
