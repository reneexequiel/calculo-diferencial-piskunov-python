"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 121.
Hallar la derivada de:  y = arccos(x)/x
Respuesta del libro: -(x + sqrt(1-x^2) arccos x)/(x^2 sqrt(1-x^2))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x', positive=True)
y = sp.acos(x)/x
respuesta_libro = -(x + sp.sqrt(1-x**2)*sp.acos(x))/(x**2*sp.sqrt(1-x**2))
resolver(y, x, respuesta_libro)
