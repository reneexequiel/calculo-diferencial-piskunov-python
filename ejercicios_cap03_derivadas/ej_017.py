"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 17.
Hallar la derivada de:  y = (x+1)^3 / x^(3/2)
Respuesta del libro: 3(x+1)^2 (x-1) / (2 x^(5/2))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (x+1)**3 / x**sp.Rational(3,2)
respuesta_libro = 3*(x+1)**2*(x-1)/(2*x**sp.Rational(5,2))
resolver(y, x, respuesta_libro)
