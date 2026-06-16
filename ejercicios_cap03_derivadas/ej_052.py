"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 52.
Hallar la derivada de:  y = ln cos(x)
Respuesta del libro: -tg x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(sp.cos(x))
respuesta_libro = -sp.tan(x)
resolver(y, x, respuesta_libro)
