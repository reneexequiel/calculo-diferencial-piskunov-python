"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 181.
Hallar y''' de:  y = ln sen x
Respuesta del libro: y''' = 2 cotg x cosec^2 x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(sp.sin(x))
respuesta_libro = 2*sp.cos(x)/sp.sin(x)**3
resolver_orden(y, x, 3, respuesta_libro)
