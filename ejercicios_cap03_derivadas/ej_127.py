"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 127.
Hallar la derivada de:  y = x arcsen x
Respuesta del libro: arcsen x + x/sqrt(1-x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = x*sp.asin(x)
respuesta_libro = sp.asin(x) + x/sp.sqrt(1-x**2)
resolver(y, x, respuesta_libro)
