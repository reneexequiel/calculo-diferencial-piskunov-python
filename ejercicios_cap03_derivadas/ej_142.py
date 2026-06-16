"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 142.
Hallar dy/dx de la funcion implicita:  y^2 = 4px
Respuesta del libro: dy/dx = 2p/y
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
p = sp.symbols('p')
F = y**2 - 4*p*x
respuesta_libro = 2*p/y
resolver_implicita(F, x, y, respuesta_libro)
