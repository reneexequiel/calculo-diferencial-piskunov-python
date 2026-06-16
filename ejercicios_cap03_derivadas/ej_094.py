"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 94.
Hallar la derivada de:  y = e^(sen x)
Respuesta del libro: cos x e^(sen x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(sp.sin(x))
respuesta_libro = sp.cos(x)*sp.exp(sp.sin(x))
resolver(y, x, respuesta_libro)
