"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 96.
Hallar la derivada de:  y = e^(cos x) sen x
Respuesta del libro: e^(cos x)(cos x - sen^2 x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.exp(sp.cos(x))*sp.sin(x)
respuesta_libro = sp.exp(sp.cos(x))*(sp.cos(x) - sp.sin(x)**2)
resolver(y, x, respuesta_libro)
