"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 167.
Para y = x^3 + 2x, en x = -1 con Dx = 0.02, hallar Dy y dy.
Respuesta del libro: Delta y = 0.098808,  dy = 0.1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
f = x**3 + 2*x
x0, dx = sp.Integer(-1), sp.Rational(2,100)
Dy = f.subs(x, x0+dx) - f.subs(x, x0)
dy = sp.diff(f, x).subs(x, x0)*dx
print('Delta y =', float(Dy), '  dy =', float(dy))
print('Libro: Delta y=0.098808, dy=0.1 ->',
      abs(float(Dy)-0.098808)<1e-6 and abs(float(dy)-0.1)<1e-9)
