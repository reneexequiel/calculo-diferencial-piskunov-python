"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 56.
Hallar la derivada de:  y = ln sqrt((1 + sen x)/(1 - sen x))
Respuesta del libro: 1/cos x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(sp.sqrt((1 + sp.sin(x))/(1 - sp.sin(x))))
respuesta_libro = 1/sp.cos(x)
resolver(y, x, respuesta_libro)
