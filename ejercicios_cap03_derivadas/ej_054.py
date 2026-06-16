"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 54.
Hallar la derivada de:  y = ln sen^2(x)
Respuesta del libro: 2 cotg x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(sp.sin(x)**2)
respuesta_libro = 2*sp.cot(x)
resolver(y, x, respuesta_libro)
