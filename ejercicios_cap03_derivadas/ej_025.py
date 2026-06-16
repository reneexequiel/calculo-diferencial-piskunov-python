"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 25.
Hallar la derivada de:  y = (a - x)/(a + x)
Respuesta del libro: -2a/(a + x)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a = sp.symbols('a')
y = (a - x)/(a + x)
respuesta_libro = -2*a/(a + x)**2
resolver(y, x, respuesta_libro)
