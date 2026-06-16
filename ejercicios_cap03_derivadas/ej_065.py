"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 65.
Hallar la derivada de:  y = log_a(x^2 + 1)
Respuesta del libro: 2x/[(x^2 + 1) ln a]
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = sp.ln(x**2 + 1)/sp.ln(a)
respuesta_libro = 2*x/((x**2 + 1)*sp.ln(a))
resolver(y, x, respuesta_libro)
