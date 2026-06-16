"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 160.
Pendiente de la tangente a la astroide  x = a cos^3 t, y = a sen^3 t
    cuando t = pi/4.
Respuesta del libro: -1
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

t, a, b = sp.symbols('t a b')
x_t = a*sp.cos(t)**3
y_t = a*sp.sin(t)**3
respuesta_libro = -1
resolver_parametrica(x_t, y_t, t, respuesta_libro, sp.pi/4)
