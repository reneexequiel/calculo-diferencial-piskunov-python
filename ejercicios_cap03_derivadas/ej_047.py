"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 47.
Hallar la derivada de:  y = a sqrt(cos(2x))
Respuesta del libro: -a sen 2x / sqrt(cos 2x)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a')
y = a*sp.sqrt(sp.cos(2*x))
respuesta_libro = -a*sp.sin(2*x)/sp.sqrt(sp.cos(2*x))
resolver(y, x, respuesta_libro)
