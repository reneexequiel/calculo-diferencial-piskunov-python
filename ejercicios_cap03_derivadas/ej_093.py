"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 93.
Hallar la derivada de:  y = (a/2)(e^(x/a) - e^(-x/a))
Respuesta del libro: (1/2)(e^(x/a) + e^(-x/a))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = a/2*(sp.exp(x/a) - sp.exp(-x/a))
respuesta_libro = (sp.exp(x/a) + sp.exp(-x/a))/2
resolver(y, x, respuesta_libro)
