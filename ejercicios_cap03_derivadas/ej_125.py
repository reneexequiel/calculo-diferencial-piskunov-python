"""
Piskunov, Cálculo Diferencial e Integral, Tomo I.
Capítulo III (Derivada y diferencial) — Ejercicios, págs. 132-133.

Ejercicio 125.
Hallar la derivada de:  u = arctg((v+a)/(1-a v))   (respecto a v)
Respuesta del libro: 1/(1+v^2)
"""
import sympy as sp
from _util import (resolver, resolver_implicita, resolver_parametrica,
                   resolver_diferencial, resolver_orden, resolver_orden_n,
                   resolver_implicita2)

v = sp.symbols('v')
a = sp.symbols('a')
y = sp.atan((v+a)/(1-a*v))
respuesta_libro = 1/(1+v**2)
resolver(y, v, respuesta_libro)
