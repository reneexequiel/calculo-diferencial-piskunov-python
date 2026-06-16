"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 116.
Hallar la derivada de:  y = arcsen(x/a)
Respuesta del libro: 1/sqrt(a^2-x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = sp.asin(x/a)
respuesta_libro = 1/sp.sqrt(a**2-x**2)
resolver(y, x, respuesta_libro)
