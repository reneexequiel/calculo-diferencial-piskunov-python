"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 190.
Hallar la derivada de orden n de:  y = x e^x
Respuesta del libro: y^(n) = e^x (x + n)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
n = sp.symbols('n', positive=True, integer=True)
y = x*sp.exp(x)
formula_libro = sp.exp(x)*(x + n)
resolver_orden_n(y, x, n, formula_libro)
