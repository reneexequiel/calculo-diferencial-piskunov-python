"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 91.
Hallar la derivada de:  y = (e^x - 1)/(e^x + 1)
Respuesta del libro: 2 e^x/(e^x + 1)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = (sp.exp(x) - 1)/(sp.exp(x) + 1)
respuesta_libro = 2*sp.exp(x)/(sp.exp(x) + 1)**2
resolver(y, x, respuesta_libro)
