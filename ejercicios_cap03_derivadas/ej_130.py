"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 130.
Hallar la derivada de:  y = arctg(sqrt((1-cos x)/(1+cos x)))   (0 < x < pi)
Respuesta del libro: 1/2   (para 0 < x < pi)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

import random
x = sp.symbols('x')
y = sp.atan(sp.sqrt((1 - sp.cos(x))/(1 + sp.cos(x))))
yp = sp.simplify(sp.diff(y, x))
print('y  =', y)
print("y' =", yp)
print('Libro  = 1/2   (valido en 0 < x < pi)')
ok = all(abs(complex(yp.subs(x, random.uniform(0.2, 3.0)).evalf()) - 0.5) < 1e-9
         for _ in range(20))
print('¿Coincide con el libro (en 0<x<pi)?', ok)
