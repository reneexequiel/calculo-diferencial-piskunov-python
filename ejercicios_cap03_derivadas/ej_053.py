"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 53.
Hallar la derivada de:  y = ln tg(x)
Respuesta del libro: 2/sen 2x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(sp.tan(x))
respuesta_libro = 2/sp.sin(2*x)
resolver(y, x, respuesta_libro)
