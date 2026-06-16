"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 185.
Hallar y'' de:  y = (a/2)(e^(x/a) + e^(-x/a))   (resultado: y/a^2)
Respuesta del libro: y'' = y/a^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = a/2*(sp.exp(x/a) + sp.exp(-x/a))
respuesta_libro = (a/2*(sp.exp(x/a) + sp.exp(-x/a)))/a**2
resolver_orden(y, x, 2, respuesta_libro)
