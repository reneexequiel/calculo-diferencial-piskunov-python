"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 177.
Hallar y^(4) de:  y = 2 sqrt(x)
Respuesta del libro: y^(4) = -15/(8 x^(7/2))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = 2*sp.sqrt(x)
respuesta_libro = -sp.Rational(15,8)*x**sp.Rational(-7,2)
resolver_orden(y, x, 4, respuesta_libro)
