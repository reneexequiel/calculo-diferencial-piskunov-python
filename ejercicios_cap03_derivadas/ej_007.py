"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 7.
Determinar la pendiente y' de la tangente a y = x^3:
    a) en x = 1   (libro: 3)
    b) en x = -1  (libro: 3)
Respuesta del libro: a) 3   b) 3
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
yp = sp.diff(x**3, x)
print('y\' =', yp)
for x0, libro in [(1, 3), (-1, 3)]:
    val = yp.subs(x, x0)
    print(f'x={x0}: pendiente={val}, libro={libro}, coincide={val==libro}')
