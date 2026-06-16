"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 123.
Hallar la derivada de:  y = x sqrt(a^2-x^2) + a^2 arcsen(x/a)
Respuesta del libro: 2 sqrt(a^2-x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
a = sp.symbols('a', positive=True)
y = x*sp.sqrt(a**2-x**2) + a**2*sp.asin(x/a)
respuesta_libro = 2*sp.sqrt(a**2-x**2)
resolver(y, x, respuesta_libro)
