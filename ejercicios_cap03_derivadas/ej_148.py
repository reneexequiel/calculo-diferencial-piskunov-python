"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 148.
Hallar dy/dx de la funcion implicita:  y^2 - 2xy + b^2 = 0
Respuesta del libro: dy/dx = y/(y-x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
b = sp.symbols('b')
F = y**2 - 2*x*y + b**2
respuesta_libro = y/(y - x)
resolver_implicita(F, x, y, respuesta_libro)
