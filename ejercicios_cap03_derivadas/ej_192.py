"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 192.
Hallar la derivada de orden n de:  y = sen^2 x
Respuesta del libro: y^(n) = -2^(n-1) cos(2x + n pi/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
n = sp.symbols('n', positive=True, integer=True)
y = sp.sin(x)**2
formula_libro = -2**(n-1)*sp.cos(2*x + n*sp.pi/2)
resolver_orden_n(y, x, n, formula_libro)
