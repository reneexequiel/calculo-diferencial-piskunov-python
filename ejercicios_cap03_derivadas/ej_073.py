"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 73.
Hallar la derivada de:  y = ln(x + sqrt(1 + x^2))
Respuesta del libro: 1/sqrt(1 + x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(x + sp.sqrt(1 + x**2))
respuesta_libro = 1/sp.sqrt(1 + x**2)
resolver(y, x, respuesta_libro)
