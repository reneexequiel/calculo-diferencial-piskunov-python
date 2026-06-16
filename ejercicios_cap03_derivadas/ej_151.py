"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 151.
Hallar dy/dx de la funcion implicita:  cos(xy) = x
Respuesta del libro: dy/dx = -(1 + y sen(xy))/(x sen(xy))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
F = sp.cos(x*y) - x
respuesta_libro = -(1 + y*sp.sin(x*y))/(x*sp.sin(x*y))
resolver_implicita(F, x, y, respuesta_libro)
