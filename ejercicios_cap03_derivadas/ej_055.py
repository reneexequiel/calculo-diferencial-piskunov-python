"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 55.
Hallar la derivada de:  y = (tg x - 1)/sec x
Respuesta del libro: sen x + cos x
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = (sp.tan(x) - 1)*sp.cos(x)
respuesta_libro = sp.sin(x) + sp.cos(x)
resolver(y, x, respuesta_libro)
