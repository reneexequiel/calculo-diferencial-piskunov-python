"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 9.
Determinar la pendiente y' de la tangente a y = sqrt(x) en x = 2.
Respuesta del libro: (1/4) sqrt(2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
yp = sp.diff(sp.sqrt(x), x)
val = sp.simplify(yp.subs(x, 2))
libro = sp.sqrt(2)/4
print('y\' =', yp)
print(f'pendiente en x=2: {val} (= {float(val):.4f})')
print('libro:', libro, '-> coincide:', sp.simplify(val-libro)==0)
