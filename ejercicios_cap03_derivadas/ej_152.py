"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 152.
Hallar dy/dx de la curva parametrica:  x = a cos t,  y = b sen t
Respuesta del libro: dy/dx = -(b/a) cotg t
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t, a, b = sp.symbols('t a b')
x_t = a*sp.cos(t)
y_t = b*sp.sin(t)
respuesta_libro = -b/a*sp.cot(t)
resolver_parametrica(x_t, y_t, t, respuesta_libro, None)
