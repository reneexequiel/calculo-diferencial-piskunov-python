"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 189.
Hallar la derivada de orden n de:  y = (1-x)/(1+x)
Respuesta del libro: y^(n) = 2(-1)^n n!/(1+x)^(n+1)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
n = sp.symbols('n', positive=True, integer=True)
y = (1-x)/(1+x)
formula_libro = 2*(-1)**n*sp.factorial(n)/(1+x)**(n+1)
resolver_orden_n(y, x, n, formula_libro)
