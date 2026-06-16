"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 27.
Hallar la derivada de:  y = (s + 4)^2/(s + 3)
Respuesta del libro: (s + 2)(s + 4)/(s + 3)^2
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

s = sp.symbols('s', positive=True)
y = (s + 4)**2/(s + 3)
respuesta_libro = (s + 2)*(s + 4)/(s + 3)**2
resolver(y, s, respuesta_libro)
