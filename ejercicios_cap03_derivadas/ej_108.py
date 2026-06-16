"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 108.
Hallar la derivada de:  y = sen(sqrt(1 - 2^x))
Respuesta del libro: -2^x ln 2 cos(sqrt(1-2^x)) / (2 sqrt(1-2^x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', negative=True)
y = sp.sin(sp.sqrt(1 - 2**x))
respuesta_libro = -2**x*sp.ln(2)*sp.cos(sp.sqrt(1 - 2**x))/(2*sp.sqrt(1 - 2**x))
resolver(y, x, respuesta_libro)
