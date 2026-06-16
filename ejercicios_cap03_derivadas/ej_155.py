"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 155.
Hallar dy/dx de la curva parametrica (folio de Descartes):
    x = 3at/(1+t^3),  y = 3a t^2/(1+t^3)
Respuesta del libro: dy/dx = t(t^3-2)/(2t^3-1)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t, a, b = sp.symbols('t a b')
x_t = 3*a*t/(1+t**3)
y_t = 3*a*t**2/(1+t**3)
respuesta_libro = t*(t**3 - 2)/(2*t**3 - 1)
resolver_parametrica(x_t, y_t, t, respuesta_libro, None)
