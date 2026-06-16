"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 15.
Hallar la derivada de:  y = 6 x^(7/2) + 4 x^(5/2) + 2x
Respuesta del libro: 21 x^(5/2) + 10 x^(3/2) + 2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = 6*x**sp.Rational(7,2) + 4*x**sp.Rational(5,2) + 2*x
respuesta_libro = 21*x**sp.Rational(5,2) + 10*x**sp.Rational(3,2) + 2
resolver(y, x, respuesta_libro)
