"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 90.
Hallar la derivada de:  y = e^x (1 - x^2)
Respuesta del libro: e^x (1 - 2x - x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(x)*(1 - x**2)
respuesta_libro = sp.exp(x)*(1 - 2*x - x**2)
resolver(y, x, respuesta_libro)
