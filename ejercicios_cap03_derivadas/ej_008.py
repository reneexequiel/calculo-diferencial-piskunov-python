"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 8.
Determinar la pendiente y' de la tangente a y = 1/x:
    a) en x = 1/2  (libro: -4)
    b) en x = 1    (libro: -1)
Respuesta del libro: a) -4   b) -1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
yp = sp.diff(1/x, x)
print('y\' =', yp)
for x0, libro in [(sp.Rational(1,2), -4), (1, -1)]:
    val = yp.subs(x, x0)
    print(f'x={x0}: pendiente={val}, libro={libro}, coincide={val==libro}')
