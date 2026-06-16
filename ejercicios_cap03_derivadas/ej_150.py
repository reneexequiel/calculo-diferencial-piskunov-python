"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 150.
Hallar dy/dx de la funcion implicita:  y = cos(x + y)
Respuesta del libro: dy/dx = -sen(x+y)/(1+sen(x+y))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x, y = sp.symbols('x y')
F = y - sp.cos(x + y)
respuesta_libro = -sp.sin(x + y)/(1 + sp.sin(x + y))
resolver_implicita(F, x, y, respuesta_libro)
