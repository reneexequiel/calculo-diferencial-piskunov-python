"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 87.
Hallar la derivada de:  y = a e^(sqrt(x))
Respuesta del libro: a/(2 sqrt(x)) e^(sqrt(x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
a = sp.symbols('a')
y = a*sp.exp(sp.sqrt(x))
respuesta_libro = a/(2*sp.sqrt(x))*sp.exp(sp.sqrt(x))
resolver(y, x, respuesta_libro)
