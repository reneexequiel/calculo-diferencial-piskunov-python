"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 194.
Demostrar que  y'' - 2y' + 2y = 0  para  y = e^x sen x
Respuesta del libro: y'' - 2y' + 2y = 0
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(x)*sp.sin(x)
expr = sp.simplify(sp.diff(y, x, 2) - 2*sp.diff(y, x) + 2*y)
print('y = e^x sen x')
print("y'' - 2y' + 2y =", expr)
print('¿Es 0?', expr == 0)
