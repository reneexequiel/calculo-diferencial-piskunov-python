"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 61.
Hallar la derivada de:  f(x) = sen(cos x)
Respuesta del libro: -sen x cos(cos x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.sin(sp.cos(x))
respuesta_libro = -sp.sin(x)*sp.cos(sp.cos(x))
resolver(y, x, respuesta_libro)
