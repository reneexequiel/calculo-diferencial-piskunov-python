"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 40.
Hallar la derivada de:  y = 2 sen(x) - cos(3x)
Respuesta del libro: 2 cos x + 3 sen 3x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = 2*sp.sin(x) - sp.cos(3*x)
respuesta_libro = 2*sp.cos(x) + 3*sp.sin(3*x)
resolver(y, x, respuesta_libro)
