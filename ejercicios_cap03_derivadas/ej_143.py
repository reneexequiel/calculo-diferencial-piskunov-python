"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 143.
Hallar dy/dx de la funcion implicita:  x^2 + y^2 = a^2
Respuesta del libro: dy/dx = -x/y
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
a = sp.symbols('a')
F = x**2 + y**2 - a**2
respuesta_libro = -x/y
resolver_implicita(F, x, y, respuesta_libro)
