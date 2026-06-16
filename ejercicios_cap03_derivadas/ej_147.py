"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 147.
Hallar dy/dx de la funcion implicita:  x^(2/3) + y^(2/3) = a^(2/3)
Respuesta del libro: dy/dx = -raiz_cubica(y/x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y', positive=True)
a = sp.symbols('a', positive=True)
F = x**sp.Rational(2,3) + y**sp.Rational(2,3) - a**sp.Rational(2,3)
respuesta_libro = -(y/x)**sp.Rational(1,3)
resolver_implicita(F, x, y, respuesta_libro)
