"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 113.
Hallar la derivada de:  y = (x-1)^(2/5) / ((x-2)^(3/4) (x-3)^(7/3))
Respuesta del libro: y (2/(5(x-1)) - 3/(4(x-2)) - 7/(3(x-3)))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = (x-1)**sp.Rational(2,5)/((x-2)**sp.Rational(3,4)*(x-3)**sp.Rational(7,3))
respuesta_libro = (x-1)**sp.Rational(2,5)/((x-2)**sp.Rational(3,4)*(x-3)**sp.Rational(7,3))*(2/(5*(x-1)) - 3/(4*(x-2)) - 7/(3*(x-3)))
resolver(y, x, respuesta_libro)
