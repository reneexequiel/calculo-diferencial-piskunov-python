"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 83.
Hallar la derivada de:  y = e^(4x+5)
Respuesta del libro: 4 e^(4x+5)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(4*x + 5)
respuesta_libro = 4*sp.exp(4*x + 5)
resolver(y, x, respuesta_libro)
