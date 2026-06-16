"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 66.
Hallar la derivada de:  y = ln((1 + x)/(1 - x))
Respuesta del libro: 2/(1 - x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.ln((1 + x)/(1 - x))
respuesta_libro = 2/(1 - x**2)
resolver(y, x, respuesta_libro)
