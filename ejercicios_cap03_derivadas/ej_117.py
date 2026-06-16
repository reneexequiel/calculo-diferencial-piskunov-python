"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 117.
Hallar la derivada de:  y = (arcsen x)^2
Respuesta del libro: 2 arcsen x / sqrt(1-x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.asin(x)**2
respuesta_libro = 2*sp.asin(x)/sp.sqrt(1-x**2)
resolver(y, x, respuesta_libro)
