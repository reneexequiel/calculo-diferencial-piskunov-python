"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 166.
Para y = 2x^2 - x, en x = 1 con Dx = 0.01, hallar el incremento Dy y la diferencial dy.
Respuesta del libro: Delta y = 0.0302,  dy = 0.03
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
f = 2*x**2 - x
x0, dx = sp.Integer(1), sp.Rational(1,100)
Dy = f.subs(x, x0+dx) - f.subs(x, x0)
dy = sp.diff(f, x).subs(x, x0)*dx
print('Delta y =', float(Dy), '  dy =', float(dy))
print('Libro: Delta y=0.0302, dy=0.03 ->',
      abs(float(Dy)-0.0302)<1e-6 and abs(float(dy)-0.03)<1e-9)
