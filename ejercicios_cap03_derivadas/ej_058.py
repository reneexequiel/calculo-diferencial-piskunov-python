"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 58.
Hallar la derivada de:  y = sen(x + a) cos(x + a)
Respuesta del libro: cos 2(x + a)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a')
y = sp.sin(x + a)*sp.cos(x + a)
respuesta_libro = sp.cos(2*(x + a))
resolver(y, x, respuesta_libro)
