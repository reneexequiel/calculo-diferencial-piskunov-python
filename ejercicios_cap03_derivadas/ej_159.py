"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 159.
Pendiente de la tangente a la cicloide  x = a(t - sen t), y = a(1 - cos t)
    cuando t = pi/2.
Respuesta del libro: 1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t, a, b = sp.symbols('t a b')
x_t = a*(t - sp.sin(t))
y_t = a*(1 - sp.cos(t))
respuesta_libro = 1
resolver_parametrica(x_t, y_t, t, respuesta_libro, sp.pi/2)
