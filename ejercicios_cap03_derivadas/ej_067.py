"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 67.
Hallar la derivada de:  y = log_3(x^2 - sen x)
Respuesta del libro: (2x - cos x)/[(x^2 - sen x) ln 3]
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.ln(x**2 - sp.sin(x))/sp.ln(3)
respuesta_libro = (2*x - sp.cos(x))/((x**2 - sp.sin(x))*sp.ln(3))
resolver(y, x, respuesta_libro)
