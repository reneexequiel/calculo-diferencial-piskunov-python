"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 187.
Hallar la derivada de orden n de:  y = a^x
Respuesta del libro: y^(n) = a^x (ln a)^n
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
n = sp.symbols('n', positive=True, integer=True)
y = a**x
formula_libro = a**x*sp.ln(a)**n
resolver_orden_n(y, x, n, formula_libro)
