"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 149.
Hallar dy/dx de la funcion implicita:  x^3 + y^3 - 3axy = 0
Respuesta del libro: dy/dx = (ay - x^2)/(y^2 - ax)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
a = sp.symbols('a')
F = x**3 + y**3 - 3*a*x*y
respuesta_libro = (a*y - x**2)/(y**2 - a*x)
resolver_implicita(F, x, y, respuesta_libro)
