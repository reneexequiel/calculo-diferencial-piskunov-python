"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 92.
Hallar la derivada de:  y = ln(e^x/(1 + e^x))
Respuesta del libro: 1/(1 + e^x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(sp.exp(x)/(1 + sp.exp(x)))
respuesta_libro = 1/(1 + sp.exp(x))
resolver(y, x, respuesta_libro)
