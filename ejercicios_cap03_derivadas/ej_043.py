"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 43.
Hallar la derivada de:  y = sen(2x) cos(3x)
Respuesta del libro: 2 cos 2x cos 3x - 3 sen 2x sen 3x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.sin(2*x)*sp.cos(3*x)
respuesta_libro = 2*sp.cos(2*x)*sp.cos(3*x) - 3*sp.sin(2*x)*sp.sin(3*x)
resolver(y, x, respuesta_libro)
