"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 153.
Hallar dy/dx de la curva parametrica:  x = a(t - sen t),  y = a(1 - cos t)
Respuesta del libro: dy/dx = cotg(t/2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t, a, b = sp.symbols('t a b')
x_t = a*(t - sp.sin(t))
y_t = a*(1 - sp.cos(t))
respuesta_libro = sp.cot(t/2)
resolver_parametrica(x_t, y_t, t, respuesta_libro, None)
