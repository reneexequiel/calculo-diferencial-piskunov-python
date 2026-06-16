"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 145.
Hallar dy/dx de la funcion implicita:  y^3 - 3y + 2ax = 0
Respuesta del libro: dy/dx = 2a/(3(1-y^2))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
a = sp.symbols('a')
F = y**3 - 3*y + 2*a*x
respuesta_libro = 2*a/(3*(1 - y**2))
resolver_implicita(F, x, y, respuesta_libro)
