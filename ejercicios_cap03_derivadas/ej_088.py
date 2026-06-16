"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 88.
Hallar la derivada de:  r = a^(theta)
Respuesta del libro: a^theta ln a
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

theta = sp.symbols('theta')
a = sp.symbols('a', positive=True)
y = a**theta
respuesta_libro = a**theta*sp.ln(a)
resolver(y, theta, respuesta_libro)
