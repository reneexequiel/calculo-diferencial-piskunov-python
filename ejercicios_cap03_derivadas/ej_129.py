"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 129.
Hallar la derivada de:  f(x) = arcsen(sqrt(sen x))
Respuesta del libro: cos x/(2 sqrt(sen x - sen^2 x))
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

x = sp.symbols('x')
y = sp.asin(sp.sqrt(sp.sin(x)))
respuesta_libro = sp.cos(x)/(2*sp.sqrt(sp.sin(x)-sp.sin(x)**2))
resolver(y, x, respuesta_libro)
