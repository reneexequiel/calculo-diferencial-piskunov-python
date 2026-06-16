"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 122.
Hallar la derivada de:  y = arcsen((x+1)/sqrt(2))
Respuesta del libro: 1/sqrt(1-2x-x^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.asin((x+1)/sp.sqrt(2))
respuesta_libro = 1/sp.sqrt(1-2*x-x**2)
resolver(y, x, respuesta_libro)
