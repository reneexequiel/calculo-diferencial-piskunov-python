"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 124.
Hallar la derivada de:  y = sqrt(a^2-x^2) + a arcsen(x/a)
Respuesta del libro: sqrt((a-x)/(a+x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = sp.sqrt(a**2-x**2) + a*sp.asin(x/a)
respuesta_libro = sp.sqrt((a-x)/(a+x))
resolver(y, x, respuesta_libro)
