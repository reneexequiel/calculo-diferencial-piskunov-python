"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 173.
Hallar y''' de:  y = raiz_quinta(x^3)  (= x^(3/5))
Respuesta del libro: y''' = (42/125) x^(-12/5)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = x**sp.Rational(3,5)
respuesta_libro = sp.Rational(42,125)*x**sp.Rational(-12,5)
resolver_orden(y, x, 3, respuesta_libro)
